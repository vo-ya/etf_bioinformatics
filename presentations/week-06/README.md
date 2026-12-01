# Week 6 — RNA-seq

Open [index.html](index.html) through the course's local server. The 30-slide deck follows the existing course presentation format, with answer reveals, speaker notes, keyboard controls, and print styling.

The [teaching guide](../../teaching/week-06.html) allocates 120 teaching minutes. A suggested ten-minute break after slide 14 is additional. Slides 12, 22, and 24 open the normalization, multiple-testing, and volcano activities in separate tabs. The [lesson](../../weeks/week-06.html) contains the fuller explanations and embedded tools.

Use arrow keys to advance, N for notes, and ? for help; see the on-screen controls. Printed slides include revealed answers. The notebook is separate 60–90-minute practice, with selected cells available for class demonstrations.

All count data are synthetic. The p-values in the volcano example are hand-assigned, with actual BH adjustment over 12 genes. This lesson teaches interpretation and experimental design; it does not run a differential-expression model.

Edit `build_slides.py`, then run `python3 presentations/week-06/build_slides.py`. Shared behavior is in `slides.js`; styles extend Week 3. Figure and interactive provenance appear in their respective READMEs and the course notices. Run `python3 scripts/check_pilot.py` for links and JavaScript syntax, and inspect the deck in a browser after layout changes.
