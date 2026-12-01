# Week 7 figures

All eight SVG figures are original course drawings. `haemoglobin.svg`, `lysozyme.svg`, `antibody.svg`, and `protein-gallery.svg` draw actual experimental coordinates from PDB entries 1A3N, 1LYZ, and 1IGT. `structure-levels.svg` combines a schematic helix with a real lysozyme trace. See [coordinate provenance](../../artifacts/week-07/README.md).

`folding.svg` is a conceptual soluble-protein sketch. `prediction.svg` is an AlphaFold2 input/output overview. `confidence.svg` contains invented PAE blocks, not model output. Biological mechanisms and interpretation limits are explained in the lesson and speaker notes.

Run `python3 diagrams/week-07/build_diagrams.py` after intentionally changing the shared coordinate data or figure source. The generator needs only the standard Python library and the committed compact dataset. SVG text remains selectable. No external image service or molecular-rendering library is required.
