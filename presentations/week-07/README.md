# Week 7 — AI and ML in life sciences

The [41-slide presentation](index.html) uses the existing browser deck, with answer
reveals, speaker notes, keyboard navigation, and print styling. Arrow keys advance;
N opens notes; ? shows help. The [lesson](../../weeks/week-07.html) provides fuller
reading text, and the [worksheet](../../practicals/week-07/exercise.html) accompanies
activities during class. Slides 6–8 explain DeepVariant through a G/A genotype
example; slides 14–21 explain protein structure, AlphaFold inputs and outputs, and
confidence. The speaker notes include teaching scripts and check questions; press
N to open them, or use the teaching guide. The [public repository guide](../../weeks/week-07.html#repositories)
links eight projects with starting tasks and setup notes for optional exploration.

Slides 7, 11, 23, 25, 28, and 36 include sourced scientific images or plots.
The [asset documentation](../../assets/week-07/README.md) records their sources,
licenses, and displayed crops; the original image files are stored locally.

The [teaching guide](../../teaching/week-07.html) allocates 120 teaching minutes:

| Slides | Topic | Minutes |
|---|---|---:|
| 1–5 | ML basics | 10 |
| 6–10 | Genomics | 15 |
| 11–13 | Cell images | 10 |
| 14–21 | Protein structure and AlphaFold | 25 |
| 22–26 | Molecule prediction and design | 15 |
| 27–35 | Biological language models (10), MedGemma and EHR case (15) | 25 |
| 36–41 | Evaluation and discussion | 20 |

An optional ten-minute break after slide 21 is additional. No live model inference
or required coding notebook is needed. Slides 16, 19, and 34 open local activities.
The medical case combines a real teaching image with unrelated fictional records;
its summaries are authored examples, not MedGemma results. The Nobel Prize slide
and its attributed Hassabis photograph remain in the AlphaFold block.

Edit `build_slides.py` and run `python3 presentations/week-07/build_slides.py` to
rebuild the deck and teaching guide. The slide timings are checked against the
120-minute total. Edit the lesson and worksheet directly. Check links and JavaScript
with `python3 scripts/check_pilot.py`, then inspect the slides and interactive
controls in a browser, including print layout.
