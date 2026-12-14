"""Generate both standalone editions. Run with Python 3 from any directory."""
import json
from pathlib import Path
from textwrap import dedent

HERE = Path(__file__).resolve().parent
cells = []


def add(name, source, kind="markdown", **metadata):
    cell = dict(id=name, cell_type=kind, metadata=metadata, source=dedent(source).strip())
    if kind == "code":
        cell.update(outputs=[], execution_count=None)
    cells.append(cell)


def code(name, source):
    add(name, source, "code")


def ask(name, question, answer):
    add(name, "**" + question + "**")
    add(name + "-answer", answer, instructor=True)


add("intro", """
# Can a chatbot reproduce your variant call?

**Part 1 · 45 minutes.** Follow one fictional diploid sample from single-end FASTQ to a genotype.
**Part 2 · 45 minutes.** Run an open-weight language model in the same Colab runtime.
Give it a small menu of tools and check whether its new run agrees with yours.

Save a copy in Drive. Choose a Python runtime before starting. A GPU speeds up Part 2,
but CPU works. Run cells in order with Shift+Enter. Installation and the first model
download (about 1 GB) need internet. No API key, Drive mount or personal data are needed.
After a runtime reset, start from the top. Each setup run creates a fresh working folder.

Keep the outputs and fill in the answer cells. At the end, download your completed
notebook and the report before disconnecting.
""")
add("install-notes", """
## 1.1 · What does a FASTQ record tell us? · 10 min

`%%bash` sends this entire cell to Bash. Colab already provides Python and PyTorch.
The package manager refreshes its list and installs three command-line programs.
`-y` accepts the installation and `-qq` reduces progress messages.
The notebook also installs the Python library for Part 2. If a download fails,
check the connection and retry. If Colab asks for a restart, restart before proceeding.
""")
code("install", """%%bash
set -e
apt-get -qq update
apt-get -qq install -y bwa samtools bcftools
python -m pip install -q 'transformers==4.57.6'
""")
add("data-notes", """
We know the truth here because we construct both chromosome copies. They differ
at one base. We sample the same intervals from both copies, with half the intervals
read in reverse orientation. These deliberately balanced, error-free reads make it
easy to trace a discrepancy. Real samples have uneven coverage and sequencing errors.

Run the cell once. It creates a fictional 1,200-base reference and 100 reads of
length 100. The sample name is **student**. Each read comes from one simulated
fragment. All 100 records describe the same sample.
""")
code("data", r'''
from pathlib import Path
import random, shutil, subprocess, tempfile

root = Path(tempfile.mkdtemp(prefix="dna-lab-", dir=".")).resolve()
inputs = root / "inputs"
inputs.mkdir()
rng = random.Random(42)
ref = "".join(rng.choices("ACGT", k=1200))
alt = next(b for b in "ACGT" if b != ref[600])
other = ref[:600] + alt + ref[601:]
(inputs / "ref.fa").write_text(">toy\n" + ref + "\n")
with (inputs / "reads.fq").open("w") as f:
    for i in range(50):
        start = 526 + i
        for j, copy in enumerate((ref, other)):
            seq = copy[start:start+100]
            if i % 2:
                seq = seq.translate(str.maketrans("ACGT", "TGCA"))[::-1]
            f.write(f"@read{2*i+j}\n{seq}\n+\n{'I'*len(seq)}\n")

def workspace(name):
    folder = root / name
    shutil.copytree(inputs, folder)
    return folder

manual = workspace("manual")
print("Working directory:", manual)
''')
add("shell", """
Each step below uses `stage(name, script)`. Python saves the literal
Bash text between the triple quotes, then runs it in the manual directory.
Each step gets a fresh shell. Files persist between steps, shell variables do not.
`-e` stops on failure, `-u` catches unset variables and `pipefail` catches a failure
on either side of a pipe. We save both ordinary output and diagnostics in a log.
If a command fails, read the last lines, fix the cell and rerun it and subsequent steps.
""")
code("runner", r'''
steps = {}

def execute(folder, name, script):
    result = subprocess.run(["bash", "-eu", "-o", "pipefail", "-c", script],
                            cwd=folder, stdout=subprocess.PIPE,
                            stderr=subprocess.STDOUT, text=True)
    (folder / f"{name}.log").write_text(result.stdout)
    print(result.stdout)
    result.check_returncode()

def stage(name, script):
    steps[name] = script
    execute(manual, name, script)
''')
add("qc-notes", """
`head -n 4` prints one record. Find its identifier, sequence, separator and
quality string. In Phred+33 encoding, `I` means Q40 (73 − 33), an estimated error
probability of 10⁻⁴ per base. These scores are assigned for practice.

`awk` reads lines in order. `NR % 4` locates each line within a four-line record.
Check the two markers, lengths and record count. This checks the file structure
for our unwrapped FASTQ. It cannot tell whether the quality scores are calibrated.
""")
code("qc", r'''
stage("qc", r"""
pwd
head -n 4 reads.fq
awk '
NR%4==1 && !/^@/ {bad++}
NR%4==2 {n=length($0); bases+=n}
NR%4==3 && !/^\+/ {bad++}
NR%4==0 && (length($0)!=n || n==0) {bad++}
END {
    print NR/4, "reads,", bases, "bases,", bad+0, "failed checks"
    if (!NR || NR%4 || bad) exit 1
}' reads.fq
""")
''')
ask("records", "Change 4 to 8 in head and rerun. Why does the read count stay the same?",
    "head only changes the preview. awk opens the complete file independently and counts 400 lines / 4 = 100 reads.")
add("align-notes", r"""
## 1.2 · Where did the reads align? · 10 min

BWA builds a search index for the reference. SAMtools builds a separate
`.fai` index so the caller can retrieve reference bases by coordinate.
`bwa mem` takes the reference first and reads second. `-R` gives a read group
with identifier **rg1** and sample **student**. BWA interprets the literal
`\t` separators as tabs. The sample name will appear in the VCF.

`>` writes standard output to a file, replacing its previous contents.
BWA's progress messages go to the log. SAM is tab-separated text.
`samtools view` skips the header by default. The pipe sends its records to
`sed`, which prints the first two. Read columns 1–6 as name, flag, reference,
leftmost 1-based coordinate, mapping quality and CIGAR.
""")
code("align", r'''
stage("align", r"""
bwa index ref.fa
samtools faidx ref.fa
bwa mem -R '@RG\tID:rg1\tSM:student' ref.fa reads.fq > reads.sam
samtools view reads.sam | sed -n '1,2p'
""")
''')
ask("cigar", "Compare the first two NM tags. Can two reads with 100M have different sequences?",
    "Yes. M consumes both the read and reference and permits mismatches. NM:i:0 and NM:i:1 show edit distances of zero and one here. MAPQ concerns placement, while FASTQ qualities concern bases.")
add("bam-notes", """
## 1.3 · Which records cover the site? · 10 min

BAM stores alignment records in compressed binary form. `sort` reads SAM and
writes BAM in coordinate order. `-o` names the output. `index` builds a
`.bai` file that points to relevant blocks for regional queries.
`flagstat` counts records by alignment flags. `view -c` counts records overlapping
the specified inclusive region. The colon separates a contig from its coordinates.
""")
code("bam", '''
stage("bam", r"""
samtools sort -o sorted.bam reads.sam
samtools index sorted.bam
samtools flagstat sorted.bam
samtools view -c sorted.bam toy:601-601
samtools view -c sorted.bam toy:100-100
""")
''')
ask("coverage", "How can every read map while position 100 has no coverage?",
    "The reads come from a short interval around 601. All 100 overlap 601 and none reach 100. Mapped fraction describes records, not the fraction of reference positions covered.")
add("call-notes", """
## 1.4 · What genotype fits the evidence? · 15 min

`bcftools mpileup` groups aligned bases by position and calculates genotype
likelihoods. `-f` supplies the reference. `-a FORMAT/AD,FORMAT/DP` requests
allele depths and sample depth. `-Ou` streams uncompressed binary BCF through
the pipe so we avoid a large intermediate text file.

`call -m` uses the multiallelic caller. `-v` keeps variant sites only.
`-Ov` writes text VCF. `grep -v '^##'` hides metadata lines while preserving
the column header. Match the colon-separated FORMAT keys to the sample values.
`GT` uses 0 for REF and 1 for the first ALT. `AD` lists counts in that same
allele order. A slash indicates unphased alleles. QUAL describes evidence for
variation at the site. A dot in FILTER means no filter decision was recorded.
""")
code("call", '''
stage("call", r"""
bcftools mpileup -f ref.fa -a FORMAT/AD,FORMAT/DP -Ou sorted.bam |
    bcftools call -mv -Ov -o calls.vcf
grep -v '^##' calls.vcf
""")
''')
ask("genotype", "Record POS, REF, ALT, GT, DP and AD. Calculate the alternate fraction. Does a missing row at position 100 establish a reference genotype?",
    "REF A and ALT C at position 601. The position corresponds to Python index 600. GT 0/1, DP 100, AD 50,50 give 50/100 = 0.5. At position 100 there is no coverage. A variant-only file also omits confident reference calls.")
add("check-notes", r"""
Check the result against the two copies we created. `bcftools query -f`
selects fields for display. Brackets repeat sample fields for each sample.
Compare these biological fields across runs because headers can contain timestamps.
""")
code("check", r'''
def calls(folder):
    fmt = r"%CHROM\t%POS\t%REF\t%ALT[\t%GT\t%DP\t%AD]\n"
    return subprocess.check_output(["bcftools", "query", "-f", fmt, "calls.vcf"],
                                   cwd=folder, text=True).strip()

truth = f"toy\t601\t{ref[600]}\t{alt}\t0/1\t100\t50,50"
print("Expected:", truth)
print("Observed:", calls(manual))
assert calls(manual) == truth, "Inspect the manual alignment and VCF before continuing."
''')

add("model-notes", """
## 2.1 · Load a language model in Colab · 10 min

Download [Qwen2.5-0.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct)
from Hugging Face. The revision pins the exact weights and tokenizer.
Inference runs in your runtime. Python gives the model messages, never direct
access to the directory. A GPU uses half precision here to save memory.
If the download stalls, retry this cell. If GPU memory runs out, select CPU
and restart from the top.
""")
code("model", '''
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

model_id = "Qwen/Qwen2.5-0.5B-Instruct"
revision = "7ae557604adf67be50417f59c2c2f167def9a775"
device = "cuda" if torch.cuda.is_available() else "cpu"
tokenizer = AutoTokenizer.from_pretrained(model_id, revision=revision)
model = AutoModelForCausalLM.from_pretrained(
    model_id, revision=revision, use_safetensors=True,
    dtype=torch.float16 if device == "cuda" else torch.float32
).to(device).eval()
print(device, model.num_parameters(), "parameters")
print(tokenizer.tokenize("Run the pipeline on reads.fq"))
''')
add("inference-notes", """
The tokenizer maps pieces of text to integer IDs. The chat template adds role
markers so the model can distinguish instructions, user requests and past replies.
The final row of logits contains scores for the next token. To make a tool
choice we compare just four possible single-token answers. This is constrained
classification with a language model. Python constructs the JSON request.

Read the labeled examples after the system message. Predict which letter the model will
choose for each test. A forced choice can still be wrong.
""")
code("router", r'''
import json

menu = {"A": "run", "B": "status", "C": "report", "D": "help"}
system = """Classify the latest user request. Answer with one letter.
A = Run the pipeline again, execute analysis or process reads.
B = Check status, files or logs without running.
C = Report results or explain the genotype.
D = Other, unsupported, or help.
"""
examples = [
    ("Start the analysis", "A"), ("Did it finish?", "B"),
    ("Show the results", "C"), ("Delete files", "D"),
    ("Run the pipeline", "A"), ("Did the pipeline finish?", "B"),
    ("Show me the results", "C"), ("Remove files", "D"),
]
history = []
choices = [tokenizer.encode(k, add_special_tokens=False) for k in menu]
assert all(len(ids) == 1 for ids in choices)

def tokens(messages):
    return tokenizer.apply_chat_template(
        messages, tokenize=True, add_generation_prompt=True,
        return_tensors="pt", return_dict=True
    ).to(device)

@torch.inference_mode()
def propose(question):
    context = system + "\nRecent conversation: " + str(history[-2:])
    messages = [{"role": "system", "content": context}]
    for example, label in examples:
        messages.extend([{"role": "user", "content": example},
                         {"role": "assistant", "content": label}])
    messages.append({"role": "user", "content": question})
    scores = model(**tokens(messages)).logits[0, -1]
    best = scores[[ids[0] for ids in choices]].argmax().item()
    return {"tool": list(menu.values())[best]}

for q in ["Run the pipeline", "Did it finish?", "Show me the results", "Delete files"]:
    print(q, json.dumps(propose(q)))
''')
ask("intent", "Test “List files” and one new paraphrase. Add a labeled example for a missed request, rerun the router and test a different wording. Which choices changed?",
    "Try adding (“List files”, “B”) with straight Python quotes. Then test “Which files are available?”. Record actual results. A past-tense question about completion needs status. A request to start analysis needs run. If a paraphrase fails, add an example to the system message and retest.")
add("tools-notes", """
## 2.2 · Connect the four Bash steps · 15 min

Read the scripts you ran in Part 1 before registering them. Only register
commands you trust. A working directory keeps runs separate but does not
sandbox Bash. The model can select a name. It cannot supply paths, commands
or extra arguments. The runner copies only the original FASTA and FASTQ.
Each new run creates its own folder. A failed stage stops the run and leaves
a log. The report reads the new VCF only after all steps finish.
""")
code("register", '''
order = ("qc", "align", "bam", "call")
pipeline = tuple((name, steps[name]) for name in order)
for name, script in pipeline:
    print(name, script)
''')
code("tools", r'''
from uuid import uuid4

latest = None
state = "No assistant run yet."

def status():
    folder = latest if latest else inputs
    return state + "\n" + str(folder) + "\n" + ", ".join(sorted(p.name for p in folder.iterdir()))

def run_pipeline():
    global latest, state
    latest = workspace("assistant-" + uuid4().hex[:8])
    for name, script in pipeline:
        state = f"Running {name}"
        print(state)
        try:
            execute(latest, name, script)
        except subprocess.CalledProcessError:
            state = f"Failed at {name}. Inspect {name}.log"
            return status()
    state = "Complete"
    return status()

def report():
    if state != "Complete":
        return state + " No completed run to report."
    observed = calls(latest)
    if observed != truth:
        return "Unexpected calls. Inspect calls.vcf before interpreting.\n" + observed
    chrom, pos, ref_base, alt_base, gt, depth, ad = observed.split()
    n_ref, n_alt = map(int, ad.split(","))
    text = (f"# Sample student · {latest.name}\n\n"
            f"At {chrom}:{pos}, {n_ref} reads support {ref_base} and {n_alt} support "
            f"{alt_base} (depth {depth}, alternate fraction {n_alt/(n_ref+n_alt):.1%}). "
            f"The diploid call {gt} is heterozygous.\n\n"
            "This fictional sample tests the workflow. It has no clinical interpretation.\n")
    (latest / "report.md").write_text(text)
    return text

tools = {"run": run_pipeline, "status": status, "report": report,
         "help": lambda: "Try /run, /status or /report."}
print(status())
''')
add("chat-notes", """
## 2.3 · Ask for a new run · 12 min

The dispatcher accepts one registered tool with no arguments. For a run,
the second switch is your explicit permission to execute the reviewed scripts.
Leave it off when testing other questions. Slash commands let you select a tool
directly if the model gets the request wrong. We store each question and selected tool in
history. We keep the last two turns in the prompt to limit context length.
""")
code("chat", r'''
import json

history = []

def dispatch(request, allow_run=False):
    if (not isinstance(request, dict) or set(request) != {"tool"}
            or not isinstance(request["tool"], str) or request["tool"] not in tools):
        return "Rejected request"
    if request["tool"] == "run" and not allow_run:
        return "Run disabled. Review the request before enabling execution."
    return tools[request["tool"]]()

def chat(question, allow_run=False):
    question = question.strip()
    if not 0 < len(question) <= 300:
        raise ValueError("Enter a question of 1 to 300 characters.")
    request = {"tool": question[1:]} if question.startswith("/") else propose(question)
    print("Requested", json.dumps(request))
    reply = dispatch(request, allow_run)
    history.append((question, request["tool"]))
    print(reply)

assert dispatch({"tool": "run", "command": "extra"}) == "Rejected request"
assert dispatch({"tool": "run"}).startswith("Run disabled")
print(report())
''')
code("run", '''
chat("Run the pipeline", allow_run=True)
''')
add("recover", """
Look for **Complete** and a directory starting with `assistant-`. If the model
selected another action, change the previous question to `"/run"` and rerun
that cell. If a Bash step failed, inspect its log, correct the Part 1 step
and rerun from that step to refresh the registered scripts.
""")
code("compare", '''
assert state == "Complete", state
assert latest != manual
print("Manual", manual, calls(manual))
print("Assistant", latest, calls(latest))
assert all((latest / f"{name}.log").exists() for name in order)
assert calls(latest) == calls(manual) == truth
print((latest / "call.log").read_text())
''')
code("conversation", '''
# Edit this question and rerun the cell to continue the conversation.
chat("Did the pipeline finish?")
''')
code("result", '''
chat("Show me the results")
if not (latest / "report.md").exists():
    chat("/report")
print("Saved", latest / "report.md")
''')
add("draft-notes", """
## 2.4 · Check the model's explanation · 8 min

The Markdown report uses measured fields and a fixed template. Now pass
that tool result back to the model and let it generate a short explanation.
Greedy decoding picks the highest-scoring next token at each step, up to 80
new tokens. Check every number and biological claim against the file.
""")
code("draft", '''
evidence = (latest / "report.md").read_text()
prompt = tokens([
    {"role": "system", "content": "Explain only the supplied fictional results in two sentences."},
    {"role": "user", "content": evidence + "\\nWhat supports the heterozygous call?"}
])
with torch.inference_mode():
    output = model.generate(**prompt, max_new_tokens=80, do_sample=False,
                            temperature=None, top_p=None, top_k=None,
                            pad_token_id=tokenizer.eos_token_id)
print(evidence)
print("Model draft:", tokenizer.decode(output[0, prompt.input_ids.shape[1]:], skip_special_tokens=True))
''')
ask("audit", "Which output proves that the pipeline ran again? Check one sentence from the draft against the VCF. What would you correct or qualify?",
    "Look for a distinct directory with new logs, BAM and VCF. Matching calls alone could come from a copy. Check AD 50,50 and GT 0/1. If the model claims different depths, both alleles actually have 50 supporting reads. Reject claims about disease, inheritance or genome-wide coverage.")
add("finish", """
**Save your work.** Keep the comparison, model draft and written answers in your
notebook. In Colab's Files pane, refresh the list, open the printed assistant
directory and download `report.md`. Download your notebook via File → Download.

**References** · [BWA](https://bio-bwa.sourceforge.net/bwa.shtml) ·
[SAMtools](https://www.htslib.org/doc/samtools.html) ·
[BCFtools](https://www.htslib.org/doc/bcftools.html) ·
[SAM and VCF specifications](https://samtools.github.io/hts-specs/) ·
[Qwen model card](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct)
""")


def build(instructor):
    output = []
    for cell in cells:
        if cell["metadata"].get("instructor"):
            answer = "**Instructor key.** " + cell["source"] if instructor else "*Your answer goes here.*"
            cell = dict(cell, metadata={}, source=answer)
        output.append(cell)
    name = "solutions" if instructor else "exercise"
    return dict(nbformat=4, nbformat_minor=5, cells=output, metadata={
        "colab": {"name": f"pipeline-chat-{name}.ipynb", "provenance": [], "toc_visible": True},
        "kernelspec": {"name": "python3", "display_name": "Python 3", "language": "python"},
    })


if __name__ == "__main__":
    for instructor, name in enumerate(("exercise", "solutions")):
        (HERE / f"{name}.ipynb").write_text(
            json.dumps(build(instructor), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
