# Colab notebooks and setup

Each available week has a standalone student `exercise.ipynb` and a complete instructor
`solutions.ipynb`. Uploading one notebook is enough: no Python helper file,
dataset download, Drive mounting, package installation, or paid accelerator
is required for the original exercises. The additional Week 5 BAM notebook
installs pysam if missing and then creates its data locally. Weeks 1–3 use these notebooks as homework. Week 4 is a guided
in-class workshop followed by consolidation and personal project planning. Extensions
are optional.

| Week | Student notebook | Instructor notebook |
|---|---|---|
| 1 | [FASTQ and confidence](week-01/exercise.ipynb) | [Reference](week-01/solutions.ipynb) |
| 2 | [Search and alignment](week-02/exercise.ipynb) | [Reference](week-02/solutions.ipynb) |
| 3 | [K-mers, graphs, and N50](week-03/exercise.ipynb) | [Reference](week-03/solutions.ipynb) |
| 4 | [Guided Python workshop](week-04/exercise.ipynb) | [Instructor answers](week-04/solutions.ipynb) |
| 5 | [Variant evidence and structural variants](week-05/exercise.ipynb) | [Instructor answers](week-05/solutions.ipynb) |
| 5 additional | [BAM files in Python](week-05/bam_exercise.ipynb) | [BAM instructor answers](week-05/bam_solutions.ipynb) |
| 6 | [RNA-seq counts and interpretation](week-06/exercise.ipynb) | [Instructor explanations](week-06/solutions.ipynb) |

## Combined practical · From FASTQ to a chatbot

[Student notebook](pipeline-chat/exercise.ipynb) · [Instructor answers](pipeline-chat/solutions.ipynb) · [Teaching schedule and setup](pipeline-chat/README.md)

Students run a Bash workflow on fictional reads, then use a locally loaded language model to rerun it and compare the variant calls. The two parts take 45 minutes each. This notebook installs command-line tools and downloads about 1 GB of model weights.

## Week 6 RNA-seq

The [Week 6 notebook](week-06/README.md) explores synthetic counts, normalization, replicate plots, PCA, and a supplied illustrative results table. It uses NumPy and Matplotlib and takes 60–90 minutes separately from class. The p-values are hand-assigned teaching inputs; no differential-expression model is fitted.

## Week 5 variant evidence

The [Week 5 notebook](week-05/README.md) is separate 60–90-minute homework.
Students change quality filters, compare strand support, plot depth, and read
two VCF records. All cells run; the tasks require edits and explanations.
The optional genotype-likelihood extension adds 10–15 minutes.

## Week 4 workshop

Follow the [Week 4 guide](week-04/README.md). Its working examples use small
edits, predictions, and explanations, with no unfinished function stubs.
Plotting is supplied and has a printed-results fallback. The optional browser
renderer previews a project; it is not a required workshop implementation task.
The separate final project carries 30% of the final grade and is completed
within six weeks, with about 24 hours of work per student. Coding projects
assume intermediate Python. Research projects are a separate choice, with
an evidence-based report and presentation and no programming deliverable.
There are no weekly milestones or interim project submissions.

## Weeks 1–3: open, run, and save

The Open in Colab badges use
`https://colab.research.google.com/github/vo-ya/etf_bioinformatics/blob/main/practicals/week-NN/exercise.ipynb`.
Weeks 1–3 are published on GitHub `main`. Alternatively, download a notebook
and use Colab's **File → Upload notebook**. An existing local Jupyter environment also works.

1. Save your own copy and use a **None / CPU** hardware accelerator setting.
2. Run **0. Run first — CPU/Python setup**. It checks Python 3.9 or later and
   explains that the code needs no installs or GPU.
3. Run **1. Create the deterministic teaching data** in Step 1. Week 1 uses
   a fixed simulation seed; Weeks 2 and 3 use literal synthetic sequences.
4. Attempt each exercise, rerun its function definition, and run its checks.
5. If needed, reveal the optional reference **after the check cell**. Running
   that form replaces the function definition; rerun the checks above it.
6. Preserve outputs, write your interpretation, save, and download the `.ipynb`.
   After a runtime restart, rerun setup/data and your completed code from the top.

The analysis code has no network requests. Colab itself and the badge image
need internet access. Week 1 optionally plots with matplotlib; its numerical
table works if plotting is unavailable. Weeks 2 and 3 need only ordinary Python.
See the [official Colab FAQ](https://research.google.com/colaboratory/faq.html)
for upload, storage, download, and CPU runtime settings.

## Weeks 1–3 reference cells and generator conventions

The original course's form mechanism is preserved: **both** a first-line
`#@title` comment and `metadata.cellView = "form"` are present. Reference
cells also carry `metadata.jupyter.source_hidden = true` for JupyterLab.
Jupyter's source-hidden flag alone is not sufficient for Colab. These forms
are learning aids, not a way to secure or withhold answer source code.

Reference functions are placed after their task's checks, with an attempt-first
warning. Student TODOs remain editable and raise `NotImplementedError` until
implemented. Running every cell after finishing the notebook also executes
reference functions; it does not show that the student implemented them unaided.
The separate instructor edition contains completed functions and interpretation
keys, making all cells executable from a fresh Python process.

[notebook_helpers.py](notebook_helpers.py) adds badges, `metadata.colab` name/
provenance/table-of-contents fields, CPU setup, data forms, and reference forms.
Only generators import it; the delivered notebooks contain all required code.
This helper follows the Apache-licensed upstream
`bioinformatis-web/coding_exercises/apply_colab_form.py` pattern. Copies of the
upstream license are retained in each week directory.

Regenerate and check from the repository root:

```sh
python3 practicals/week-01/build_notebook.py
python3 practicals/week-02/build_notebook.py
python3 practicals/week-03/build_notebook.py
python3 practicals/week-04/build_notebook.py
python3 -m unittest discover -s tests -p 'test_week0*_practical.py'
```

Builds are deterministic. Tests execute complete instructor notebooks from
empty namespaces, test student attempt → reveal → rerun-check workflows,
validate form packaging, and check the computational results independently.
