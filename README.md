# Bioinformatics for Engineers

**Course website:** [vo-ya.github.io/etf_bioinformatics](https://vo-ya.github.io/etf_bioinformatics/)

**90-minute practical:** [From FASTQ to a chatbot that reruns the analysis](#from-fastq-to-a-chatbot-that-reruns-the-analysis)

**Student projects:** [Project catalogue and final submission requirements](projects/README.md)
— seven research and seven coding options, including LLM projects.

A ten-week introductory course for engineering students. **Weeks 1–7 are published**.
Weeks 1–3 include lessons, browser presentations, interactive activities,
Colab homework, and instructor guides. Week 4 adds a guided Python workshop,
a Smith–Waterman simulator, and research and coding project examples.
Week 5 adds variant calling and structural variants, interactive slides,
a guided exercise, and a separate BAM practical. Week 6 adds RNA-seq, three interactive
activities, and a guided notebook. Its class has 120 teaching minutes with any break
additional; the notebook is separate 60–90-minute practice. Week 7 adds AI and ML in life sciences, including AlphaFold and MedGemma,
three local interactive tools, and a class discussion worksheet,
also within 120 teaching minutes excluding breaks. Later weeks will be published separately.

## Week 1: Reading life as data

- [Student lesson](weeks/week-01.html)
- [Presentation](presentations/week-01/index.html)
- [Homework in Colab](https://colab.research.google.com/github/vo-ya/etf_bioinformatics/blob/main/practicals/week-01/exercise.ipynb)
- [Download student notebook](practicals/week-01/exercise.ipynb)
- [Instructor notebook](practicals/week-01/solutions.ipynb)
- [Teaching guide](teaching/week-01.html)

HTML files need a browser to display as course pages. Clone or download the
repository, then run this command from its root:

```sh
python3 -m http.server 8765 --bind 127.0.0.1
```

Open [the course home page](http://127.0.0.1:8765/). The static site has no build
step; diagrams, scripts, and styles are included. Colab opens the notebook
directly from GitHub and requires internet access.

The lesson follows a fictional experiment involving two cultures of eukaryotic
cells, one growing more slowly after a change in conditions. Students distinguish
DNA sequence, RNA abundance, and protein activity before choosing a measurement.
The sequencing introduction connects physical DNA fragments, instrument signals,
and reported reads, then compares Illumina, Oxford Nanopore, and PacBio HiFi.

The presentation embeds translation, nanopore, and FASTQ activities and includes
a live Phred score control with the equation Q = −10 log₁₀(p_error).
Two identical toy reads with different quality scores connect class to homework.
These reads and the synthetic homework dataset are independent illustrations;
they do not provide experimental evidence about either fictional culture.

## Week 2: Sequence alignment and search

- [Student lesson](weeks/week-02.html)
- [32-slide presentation](presentations/week-02/index.html)
- [Homework in Colab](https://colab.research.google.com/github/vo-ya/etf_bioinformatics/blob/main/practicals/week-02/exercise.ipynb)
- [Download student notebook](practicals/week-02/exercise.ipynb)
- [Instructor notebook](practicals/week-02/solutions.ipynb)
- [Teaching guide](teaching/week-02.html)

Find every exact placement, compare gapped alignments, distinguish global,
local, and fitting objectives, and interpret sequence-search results. The deck
includes a worked dynamic-programming cell, candidate-window cost comparison,
and a graphical explanation of query coverage versus average read depth.
Seven interactive activities use small synthetic examples. Timing labels and
the break slide are omitted from the deck; instructor pacing stays in the guide.

The homework scaffolds exact search, aligned-pair scoring, and a global score
table with supplied traceback. It needs only the Python standard library.
Edit [the generator](practicals/week-02/build_notebook.py), then rebuild both
notebook editions. See the [presentation guide](presentations/week-02/README.md)
and [homework guide](practicals/week-02/README.md) for scope and verification.

```sh
python3 practicals/week-02/build_notebook.py
python3 -m unittest discover -s tests -p 'test_week02_practical.py'
node tests/test_week02_tools.js
python3 scripts/check_pilot.py
```

## Week 3: Reconstructing DNA from fragments

- [Student lesson](weeks/week-03.html)
- [40-slide presentation](presentations/week-03/index.html)
- [Homework in Colab](https://colab.research.google.com/github/vo-ya/etf_bioinformatics/blob/main/practicals/week-03/exercise.ipynb)
- [Download student notebook](practicals/week-03/exercise.ipynb)
- [Instructor notebook](practicals/week-03/solutions.ipynb)
- [Teaching guide](teaching/week-03.html)

Compare mean depth with breadth, reconstruct exact overlaps, build k-mer graphs,
and examine repeat ambiguity and assembly statistics. The 40-slide deck includes
worked examples of read boundaries, changing k, errors in overlapping windows,
branch support, scaffolds, and N50's changing denominator. Its break slide and
timing labels are removed; instructor pacing remains in the teaching guide.

The homework covers k-mer counts within separate reads, graph construction,
spelling a supplied path, and N50. Both notebook editions omit timing labels and
include worked reminders about read boundaries and N50. The tasks use only the
Python standard library. Edit [the generator](practicals/week-03/build_notebook.py)
before rebuilding the notebooks.

```sh
python3 -m unittest discover -s tests -p 'test_week03_practical.py'
node tests/test_week03_tools.js
node tests/test_week03_interactions.js
python3 scripts/check_pilot.py
```

## Week 4: Guided Python and project ideas

- [Workshop page and project menu](weeks/week-04.html)
- [Student notebook](practicals/week-04/exercise.ipynb)
- [Instructor notebook](practicals/week-04/solutions.ipynb)
- [Teaching plan](teaching/week-04.html)
- [Notebook authoring and checks](practicals/week-04/README.md)

Students work through seven small steps: strings, positions, GC arithmetic,
loops, windows, lists, and a supplied plot. Every example runs; students predict,
make small edits, and explain outputs. An optional two-track browser previews
one possible project. A standalone Smith–Waterman appendix adds editable
sequences and scoring, a DP table, cell-by-cell inspection, and traceback.
The menu contains [two full research examples](weeks/week-04.html#research-projects)
and [two full coding examples](weeks/week-04.html#coding-projects), followed by
[ten one-line alternatives](weeks/week-04.html#more-project-ideas). The full
coding examples are a genome-region browser and an LLM bioinformatics
question-answering tool with source-support evaluation. Research and coding
remain separate project types; the alternatives also include LLM topics.
Each final project carries **30% of the
final grade**, with **six weeks** to complete approximately **24 hours of work
per student** (four hours per week). The final package includes the work,
its validation, a report, and an explanation or demonstration. There are no
weekly milestones or interim submissions; the classroom examples are starting
points rather than complete project submissions.

The 180-minute class includes a ten-minute break, 115 minutes of guided setup
and coding, 40 minutes introducing projects, and 15 minutes for exit work and
handoff. A separate 60–90-minute follow-up consolidates Python and includes
personal project-planning notes, whose preparation counts toward the project
budget. Week 5 follows with variant calling and structural variants.

## Week 5: Variant calling and structural variants

- [Student guide](weeks/week-05.html)
- [40-slide browser presentation](presentations/week-05/index.html)
- [Exercise notebook](practicals/week-05/exercise.ipynb)
- [Instructor answers](practicals/week-05/solutions.ipynb)
- [Additional BAM exercise](practicals/week-05/bam_exercise.ipynb) and [BAM instructor answers](practicals/week-05/bam_solutions.ipynb)
- [Teaching guide and 180-minute schedule](teaching/week-05.html)

Inspect synthetic pileups, compare genotype evidence, and use read depth,
paired ends, split reads, and assembly to investigate structural variants.
Six original SVG figures and the notebook share the worked examples. The
separate 60–90-minute exercise uses short runnable cells with editing and
interpretation tasks. A binary genotype-likelihood extension is optional.
The deck has answer reveals, notes, keyboard controls, and print styling.
Five live activities let students filter reads, vary genotype evidence, rearrange
sequence blocks, inspect coverage cases, and check VCF coordinates. The same
activities appear in the student guide.
See the presentation and notebook READMEs for authoring and verification.
The additional BAM notebook uses pysam to create, inspect, filter, and write real
BAM files; it needs an initial package install if pysam is missing. It is separate
75–90-minute practice, with locally generated data and no genome download.

## Week 6: RNA-seq

- [Student lesson](weeks/week-06.html) and [32-slide presentation](presentations/week-06/index.html)
- [Student notebook](practicals/week-06/exercise.ipynb) and [instructor explanations](practicals/week-06/solutions.ipynb)
- [Teaching guide and 120-minute schedule](teaching/week-06.html)
- [Adapted interactive tools](artifacts/week-06/README.md) and [figure provenance](diagrams/week-06/README.md)

The lesson connects RNA sampling and counts to normalization, experimental design,
replicate plots, PCA, effect sizes, multiple testing, volcano plots, and heatmaps.
It uses 120 teaching minutes; a suggested ten-minute break is additional.
The notebook is separate 60–90-minute practice with selected in-class demonstrations.
Three tools adapt normalization, false-discovery simulation, and volcano exploration
from the original bioinformatis-web repository. Counts are synthetic; p-values in
the shared result table are hand-assigned teaching inputs, with BH adjustment
calculated over all 12 genes. No differential-expression model is fitted.

## Week 7: AI and ML in life sciences

- [Student lesson](weeks/week-07.html) and [41-slide presentation](presentations/week-07/index.html)
- [Class discussion worksheet](practicals/week-07/exercise.html)
- [Teaching guide and 120-minute schedule](teaching/week-07.html)
- [Structure explorer](artifacts/week-07/01-structure-explorer.html), [confidence lab](artifacts/week-07/02-confidence-lab.html), and [medical evidence activity](artifacts/week-07/03-medical-evidence.html)

A discussion-led lecture on genomics, cell images, AlphaFold, molecule design,
biological language models, MedGemma, and model evaluation. The medical case uses
a published teaching radiograph with unrelated fictional EHR records and authored
summaries; no live model inference is performed. Activities fit within the 120
teaching minutes, with any break additional. The core tools use local assets.

Single-cell analysis is not assigned a replacement week; the Week 9 topic remains
to be confirmed.


## From FASTQ to a chatbot that reruns the analysis

[Open the student notebook in Colab](https://colab.research.google.com/github/vo-ya/etf_bioinformatics/blob/main/practicals/pipeline-chat/exercise.ipynb) ·
[Download the notebook](practicals/pipeline-chat/exercise.ipynb) ·
[Instructor answers in Colab](https://colab.research.google.com/github/vo-ya/etf_bioinformatics/blob/main/practicals/pipeline-chat/solutions.ipynb) ·
[Teaching guide](practicals/pipeline-chat/README.md)

This separate **90-minute practical** combines variant calling from Week 5
with model evaluation from Week 7.

1. **Run the Bash pipeline (45 min).** Align simulated FASTQ reads with BWA,
   sort and index the BAM file with SAMtools, then call variants with BCFtools.
   Check the genotype and allele counts against the known change in the sample.
2. **Connect the chatbot (45 min).** Load Qwen2.5-0.5B-Instruct and ask it to
   rerun the same Bash steps in a fresh directory. Compare the two VCFs and
   check the model’s explanation against the read counts.

Use the same Colab runtime for both parts. Setup requires internet access to
install the tools and download about 1 GB of model weights. A CPU works, and
a GPU can speed up inference. No API key is needed.

## Week 1 homework and authoring

The notebooks contain their own deterministic teaching dataset and need no
repository clone, Drive mount, data download, or package installation.
Matplotlib is optional; a positional table is available without it. Students
complete scaffolded Python functions and interpret quality filtering. Optional
reference cells follow the exercise checks. See [homework setup](practicals/README.md).

Edit [the notebook generator](practicals/week-01/build_notebook.py) before
rebuilding the student and instructor notebooks. Edit the presentation's
HTML/CSS/JavaScript directly; its [guide](presentations/week-01/README.md)
describes controls and slide structure. [AGENTS.md](AGENTS.md) records the course
writing rules. Instructor timing remains in the teaching guide.

## Verification

```sh
python3 practicals/week-01/build_notebook.py
python3 scripts/check_pilot.py
python3 -m unittest discover -s tests -p 'test_week01_practical.py'
node tests/test_week01_interactions.js
node tests/test_week01_tools.js
```

The structural checker verifies local HTML links, fragments, duplicate IDs, and
JavaScript syntax. Notebook tests execute the delivered instructor notebook in
a fresh namespace, check numerical results, and verify that generated outputs
match the delivered files. JavaScript tests check the interactive calculations.

Chrome review covered the sequencing slide layouts, Phred slider, embedded
translation and nanopore activities, FASTQ validation, and return to the deck.
The notebook has been executed locally; a Colab UI run, print preview, and
fullscreen remain separate manual checks.

## Sources and licences

Selected teaching ideas, tools, and illustrations derive from `bioinformatis-web`.
See [third-party notices](THIRD_PARTY_NOTICES.md), the
[tool inventory](artifacts/week-01/README.md), and the
[figure inventory](diagrams/week-01/README.md). Adapted Apache 2.0 material retains
its source notices and [upstream licence](third_party/bioinformatis-web-LICENSE).
The repository's root licence is [GPL-3.0](LICENSE). Restricted upstream logos
are not included.
