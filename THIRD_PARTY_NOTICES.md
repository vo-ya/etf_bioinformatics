# Third-party notices

The Week 1 interactive tools derive from **bioinformatis-web**, the prior bioinformatics teaching repository. Its Apache License 2.0 is preserved in [third_party/bioinformatis-web-LICENSE](third_party/bioinformatis-web-LICENSE).

Reused source paths:

- `assets/styles.css` and `assets/lecture.css` → the same relative paths; original design tokens and lecture layout retained. Pilot-specific additions are in `assets/pilot.css`.
- `markdown_resources/lesson1_md_files/lecture-01.md` and selected ideas from L14 → `weeks/week-01.html`; rewritten, shortened prose, new classroom examples and timetable.
- `coding_exercises/lecture-01/build_notebook.py` → teaching ideas for the rewritten practical; see `practicals/week-01/README.md` and its retained upstream license.
- `artifacts/lecture-01/01-dna-explorer.html` → `artifacts/week-01/01-dna-explorer.html`.
- `artifacts/lecture-01/06-fastq-inspector.html` → `artifacts/week-01/02-fastq-inspector.html` and `fastq-core.js` (adapted interface and quality decoding concepts; rewritten parser and rendering).
- `artifacts/_shared/artifact-theme.css` → the same relative path, unchanged palette, typography tokens and base styles.
- `artifacts/_shared/resize.js` → the same relative path, same iframe resize messaging; height measurement adapted to allow shrinking after results are hidden.

The modified files carry modification notices. Adaptations add week-specific prompts, explicit sequence orientations, stricter validation, per-base expected-error calculations, local FASTQ upload, and trailing-quality trimming with retained-data summaries. They remove external font, chart and mathematics dependencies so the selected tools work offline. The prior repository’s logos and restricted logo assets are not included.

## Week 1 diagrams

Ten SVGs in `diagrams/week-01/` are adapted from the same Apache-2.0 source repository:

| Upstream path | Local filename |
|---|---|
| `diagrams/lecture-01/01-cell-organelles.svg` | `cell-organelles.svg` |
| `diagrams/lecture-01/02-dna-double-helix.svg` | `dna-double-helix.svg` |
| `diagrams/lecture-01/03-central-dogma-flow.svg` | `central-dogma.svg` |
| `diagrams/lecture-01/05-bioinformatics-pipeline.svg` | `analysis-pipeline.svg` |
| `diagrams/lecture-01/11-nanopore-squiggle.svg` | `nanopore-signal.svg` |
| `diagrams/lecture-01/12-fastq-anatomy.svg` | `fastq-anatomy.svg` |
| `book/figures/ch01/f3-intensity-trace.svg` | `basecalling-signal.svg` |
| `book/figures/ch01/f4-phred-encoding.svg` | `phred-encoding.svg` |
| `diagrams/lecture-01/04-genetic-code-table.svg` | `genetic-code.svg` |
| `diagrams/lecture-01/09-adapter-structure.svg` and paired-end teaching idea in `diagrams/lecture-03/03-read-types.svg` | `library-preparation.svg` |

The adaptations retain the original drawing style and palette. They correct strand-end labeling, FASTQ position/quality consistency, the nanopore highlighted sequence, ASCII quality encoding, and position tick locations; they clarify biological scope and estimated uncertainty, update course coverage, and repair clipped labels. Details and source references are in [the figure review](diagrams/week-01/README.md). Each modified SVG includes its upstream source path and a modification notice. No upstream logo assets were copied.

## Translation and nanopore tools

`artifacts/week-01/03-central-dogma.html` adapts upstream
`artifacts/lecture-01/02-central-dogma.html`.
`artifacts/week-01/04-nanopore-squiggle.html` adapts upstream
`artifacts/lecture-01/05-nanopore-squiggle.html`.
They retain Apache 2.0 source/modification notices and local theme/resize support.
The translator labels coding-strand transcription, reading frames, and stop
signals. The nanopore activity uses invented signal models. Both add input
validation and explicit model limits and remove remote font dependencies.
See the [Week 1 tool inventory](artifacts/week-01/README.md).

The library-preparation diagram adds adapter read-through, optional PCR lineage,
explicit read orientations, and an unsequenced middle to the original
adapter/insert composition and paired-read idea. It omits the source's
mixed-scale technology comparison and performance claims.

## Colab packaging

The direct GitHub Colab launch links and collapsible reference-cell packaging
follow the original repository's lecture pages and
`coding_exercises/apply_colab_form.py`. The shared helper uses both
`#@title` and `metadata.cellView = "form"`, with portable Jupyter source-hidden
metadata. Setup checks, deterministic-data instructions, launch URLs, and the
adapted exercise/reference pairs are specific to this repository.

The optional input/settings/result/limit prompts in the homework handoff adapt
reproducibility themes from upstream
`markdown_resources/lesson14_md_files/lecture-14.md`. Their wording and examples
are specific to this assignment.

## Week 2 material

Week 2 rewrites and condenses curriculum ideas from upstream `lectures/lecture-02.html`,
`lectures/lecture-19.html`, and their coding exercises. The lesson, small browser
algorithms, and scaffolded notebook tasks are authored for this ten-week course.
The notebook packaging continues Week 1. The upstream licence is retained in
`practicals/week-02/LICENSE.upstream.txt`.

Five illustrations in `diagrams/week-02/` retain Apache 2.0 source and modification notices:

| Upstream path | Local filename |
|---|---|
| `diagrams/lecture-02/01-alignment-problem-overview.svg` | `alignment-context.svg` |
| `diagrams/lecture-02/02-brute-force-sliding.svg` | `sliding-search.svg` |
| `diagrams/lecture-02/08-smith-waterman-matrix.svg` | `local-alignment-matrix.svg` |
| `diagrams/lecture-02/10-seed-and-extend-pipeline.svg` | `seed-and-extend.svg` |
| `diagrams/lecture-19/12-blast-output.svg` | `search-hit-evidence.svg` |

The adaptations correct sliding positions and comparison counts, verify the
local-alignment matrix, remove unsupported performance and significance claims,
and replace the search report with explicitly synthetic identity/coverage
arithmetic. See [the Week 2 figure review](diagrams/week-02/README.md).
The source examples have their own labelled sequences and coordinate conventions.


Additional Week 2 adaptations retain Apache 2.0 source and modification notices:

| Upstream path | Local path |
|---|---|
| `artifacts/lecture-02/01-brute-force.html` | `artifacts/week-02/01-brute-force.html` |
| `artifacts/lecture-02/05-smith-waterman.html` | `artifacts/week-02/02-smith-waterman.html` |
| `artifacts/lecture-19/03-evalue-calculator.html` | `artifacts/week-02/03-evalue-explorer.html` |
| `diagrams/lecture-19/10-database-scaling.svg` | `diagrams/week-02/search-space.svg` |
| `diagrams/lecture-02/09-cigar-rle-diagram.svg` | `diagrams/week-02/cigar-walkthrough.svg` |

Exact search retains overlapping hits; the alignment animator uses a verified
local-alignment core. The E-value explorer removes categorical significance and
homology verdicts and illustrates a simplified effective-search-space model.
The CIGAR example adds checked aligned sequences, operation counts, query and
reference consumption, and coordinates. Tools use local styles and have no
remote font or script requirements. See the [tool inventory](artifacts/week-02/README.md)
and [figure inventory](diagrams/week-02/README.md).

`diagrams/week-02/coverage-comparison.svg` is an original course illustration
using synthetic placements. Definition sources are linked in the lesson and
speaker notes. The worked global cell and fitting/candidate-window explanations
are authored for this course.

## Week 3 assembly material

The lesson and homework narrow ideas from `lectures/lecture-03.html`,
`markdown_resources/lesson3_md_files/lecture-03.md`, and
`coding_exercises/lecture-03/build_notebook.py` in `bioinformatis-web`.
The short examples, overlap workbench, ambiguity comparison, and notebook tasks
were written for the 180-minute session. The original design and selected SVG
layouts remain recognizable in the following adaptations:

| Upstream path | Local path |
|---|---|
| `artifacts/lecture-03/01-coverage-simulator.html` | `artifacts/week-03/01-coverage-simulator.html` |
| `artifacts/lecture-03/03-debruijn-builder.html` | `artifacts/week-03/02-debruijn-builder.html` |
| `artifacts/lecture-03/04-eulerian-path.html` | Traversal ideas in `artifacts/week-03/02-debruijn-builder.html` |
| `artifacts/lecture-03/06-n50-calculator.html` | `artifacts/week-03/03-n50-calculator.html` |
| `diagrams/lecture-03/01-denovo-vs-resequencing.svg` | `diagrams/week-03/mapping-vs-assembly.svg` |
| `diagrams/lecture-03/04-coverage-distribution.svg` | `diagrams/week-03/coverage-distribution.svg` |
| `diagrams/lecture-03/07-overlap-graph.svg` | `diagrams/week-03/overlap-graph.svg` |
| `diagrams/lecture-03/06-debruijn-graph.svg` | `diagrams/week-03/debruijn-graph.svg` |
| `diagrams/lecture-03/09-repeat-collapse.svg` | `diagrams/week-03/repeat-ambiguity.svg` |
| `diagrams/lecture-03/11-n50-metric.svg` | `diagrams/week-03/n50-metric.svg` |

Adaptations retain Apache 2.0 notices and local theme/resize support. Changes
include exact finite-target coverage arithmetic, explicit graph conventions,
separate observed support and edge multiplicity, validated traversal choices,
and base-weighted N50 with correctness caveats. The original topology-inspector
and automatic error-correction tools are outside the required session. Source
paths, substantial figure revisions, and model limits are recorded in the
[tool inventory](artifacts/week-03/README.md) and
[figure inventory](diagrams/week-03/README.md).

The branch-evidence diagram additionally adapts
`book/figures/ch03/f3-topology-cleanup.svg`. It replaces automatic branch removal
with two verified paths, synthetic whole-path read counts, and alternative
follow-up evidence. Its source and modifications are recorded in the SVG and
[figure inventory](diagrams/week-03/README.md).

The four illustrations `coverage-worked.svg`, `coverage-order.svg`,
`k-connectivity.svg`, and `contig-scaffold.svg` are original course diagrams.
The lesson, slide notes, and notebook explanations use synthetic worked examples.

## Week 4 workshop

Week 4 examples, invented DNA, annotation intervals, project briefs, and the
rendered preview were authored for this course. The notebook generator uses
the shared helper for Colab URLs and form metadata; its upstream Apache 2.0
packaging attribution remains in `practicals/week-04/LICENSE.upstream.txt`.
Python, matplotlib, UCSC, sequencing-provider documentation, and the T2T paper
are linked as references in the materials; their images and prose are not copied.

## Week 5 variant calling and structural variants

Topic selection draws on the original `bioinformatis-web` Lecture 4 variant
curriculum. Week 5 prose, synthetic datasets, worked calculations, and six SVG
figures were authored for this course. No original Lecture 4 images or tools
were copied. VCF definitions and SV evidence are referenced to the hts-specs
specification and GATK documentation in the materials. Presentation controls
reuse this repository's existing browser deck. Notebook form packaging uses
the shared helper, with its upstream license retained in
`practicals/week-05/LICENSE.upstream.txt`.

## Week 6 RNA-seq adaptations

The three activities in `artifacts/week-06/` adapt the original
`bioinformatis-web` normalization (`lecture-05/05-normalization.html`),
multiple-testing (`lecture-06/04-fdr-simulator.html`), and volcano
(`lecture-06/01-volcano-explorer.html`) tools. The splicing illustration adapts
`diagrams/lecture-05/01-splicing-isoforms.svg`. Source revision:
`fd22d8348aacc177e99fe67ee3d252ee59fc9306`.

The upstream Apache-2.0 license remains in
[third_party/bioinformatis-web-LICENSE](third_party/bioinformatis-web-LICENSE).
[Tool provenance](artifacts/week-06/README.md) and
[figure provenance](diagrams/week-06/README.md) describe modifications, including
new synthetic datasets, strict validation, explicit missing estimates, and
corrected FDP/FDR and simulation labels. Six other Week 6 figures, lesson prose,
notebook tasks, and teaching examples were created for this course version.

## Week 7 experimental structure data

The original Week 7 viewer and SVG figures use reduced coordinates from PDB
entries [1A3N](https://www.rcsb.org/structure/1A3N),
[1LYZ](https://www.rcsb.org/structure/1LYZ), and
[1IGT](https://www.rcsb.org/structure/1IGT), retrieved on 2026-12-01.
PDB archive data are released under the [CC0 1.0 public-domain dedication](https://www.wwpdb.org/about/usage-policies).
Entry attribution, download URLs, transformations, and source checksums are
recorded in [the activity documentation](artifacts/week-07/README.md) and its
compact dataset. Images were newly rendered from the coordinates; no RCSB
illustrations are copied. The confidence activity contains original synthetic
examples, not AlphaFold model output. Scientific references are linked in the
[Week 7 lesson](weeks/week-07.html#sources).

## Week 7 Nobel Week photograph

`assets/week-07/demis-hassabis-nobel-week-2024.jpg` is a Wikimedia thumbnail
of [Demis Hassabis, 2024 Nobel Prize Laureate in Chemistry 5 (cropped)](https://commons.wikimedia.org/wiki/File:Demis_Hassabis,_2024_Nobel_Prize_Laureate_in_Chemistry_5_(cropped).jpg).
Photograph by John Sears, 7 December 2024, Stockholm; crop by Zio27.
Licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
The existing Commons crop is used without further edits; it remains under
that license. Credit and source/license links appear on slide 18.

## Week 7 AI/ML medical-image case

The teaching radiograph `assets/week-07/chest-radiograph.jpg` is by Mikael
Häggström, from [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:X-ray_of_lobar_pneumonia.jpg),
under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). The original
arrow is retained. The accompanying course EHR is fictional and does not describe
the original patient. See [asset provenance](assets/week-07/README.md).

The AI/ML topic selection draws on `bioinformatis-web` Lectures 16 and 26. New
slide prose and the medical-evidence activity are authored for this course.

## Week 7 AI/ML figures and example repositories

The deck and lesson include figures from DeepVariant (Google), Cellpose (HHMI),
RFdiffusion (University of Washington), Nucleotide Transformer / SegmentNT
(Dalla-Torre et al., InstaDeep), and scikit-learn, plus Vaccinationist’s
public-domain caffeine drawing from Wikimedia Commons. Full source URLs,
credits, license notices, and the panels displayed on slides are recorded in
[the Week 7 asset documentation](assets/week-07/README.md#aiml-figures).

BSD notices are preserved in [assets/week-07/licenses](assets/week-07/licenses).
The SegmentNT figure and displayed crop retain CC BY-NC-SA 4.0. Cellpose separately
specifies CC-BY-NC terms for its annotated dataset and training data. These
third-party terms are not replaced by the repository’s license. Public code
repositories linked in the lesson have their own code, data, and weight terms.
