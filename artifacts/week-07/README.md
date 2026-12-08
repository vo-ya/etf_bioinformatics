# Week 7 interactive activities

The protein tools are original course implementations using the existing shared course styling and iframe resize helper. They run with local assets, with no CDN, login, external API, or prediction job.

## Structure explorer

`01-structure-explorer.html` renders real experimental PDB coordinates as C-alpha traces. It supports pointer dragging, keyboard arrows, rotation buttons, chain selection, residue inspection, zoom, feature highlighting, and reset. The residue selector provides numerical/text access without precise pointer use. Static lesson figures and worked observations provide an alternative.

| Entry | Source | Local representation |
|---|---|---|
| 1A3N | [Human deoxyhaemoglobin](https://www.rcsb.org/structure/1A3N), Tame and Vallone | 572 resolved C-alpha positions; 4 chains; heme atoms retained |
| 1LYZ | [Hen egg-white lysozyme](https://www.rcsb.org/structure/1LYZ), Diamond | 129 C-alpha positions; Glu35/Asp52 backbone positions highlighted |
| 1IGT | [Mouse IgG2a antibody](https://www.rcsb.org/structure/1IGT), Harris et al. | 1,316 C-alpha positions; 2 heavy and 2 light chains; no antigen |

Coordinates were retrieved on 2026-12-01. Source URLs and SHA-256 hashes are embedded in `data/structures.json`. PDB archive data are available under [CC0 1.0](https://www.wwpdb.org/about/usage-policies). These are newly drawn views, not copied RCSB illustrations.

`build_data.py` downloads the PDB files using curl, selects one C-alpha per residue (blank/A alternate locations), retains haemoglobin heme atoms, and applies a rigid rotation/translation for a useful initial view. It does not alter relative molecular geometry. Backbone segments spanning more than 4.5 Å are omitted to avoid drawing across unresolved gaps. Waters, sugars, and most atoms are intentionally omitted. The compact JSON and JS contain the same dataset. Regeneration requires NumPy and internet access; viewing does not.

This trace is not a surface, an all-atom model, an energy model, or a validation tool. Hiding a chain changes only its visibility. Gold catalytic-region highlights mark C-alpha positions, not reactive side-chain atoms. No experimental B-factor is interpreted as pLDDT.

## Confidence lab

`02-confidence-lab.html` uses an invented 80-residue example. Domains A/B have pLDDT 94/92; the linker has 45. Within-domain PAE is 2 Å; between-domain PAE is 18 Å or 3 Å depending on the chosen scenario. Linker-associated off-diagonal values are 25 Å. The diagonal is zero. Values are deliberately symmetric; real PAE need not be.

Rows identify aligned-on residues; columns identify evaluated residues. Sliders and a textual readout provide access without colour discrimination or clicking a matrix cell. The cartoon-angle control only illustrates alternative geometry; it does not calculate confidence or alternative probabilities.

Scientific references: [EMBL-EBI pLDDT](https://www.ebi.ac.uk/training/online/courses/alphafold/inputs-and-outputs/evaluating-alphafolds-predicted-structures-using-confidence-scores/plddt-understanding-local-confidence/), [EMBL-EBI PAE](https://www.ebi.ac.uk/training/online/courses/alphafold/inputs-and-outputs/evaluating-alphafolds-predicted-structures-using-confidence-scores/pae-a-measure-of-global-confidence-in-alphafold-predictions/), and [AlphaFold DB FAQ](https://alphafold.ebi.ac.uk/faq).

The optional real AlphaFold database entry is an external link, not a locally bundled prediction. Local PDB structures are experimental; local confidence examples are synthetic. No AlphaFold coordinate download is required for the lesson.

## Authoring and checks

Edit `build_activities.py` for page content; `activities.js` for UI; `protein-core.js` for geometry and synthetic confidence rules. Rebuild pages with `python3 artifacts/week-07/build_activities.py`. Rebuild coordinate snapshots only when intentionally updating data with `python3 artifacts/week-07/build_data.py`; review the source hashes and examples afterward.

Run `node tests/test_week07_tools.js` and `python3 scripts/check_pilot.py`. Browser testing should additionally verify rotation, residue/chain selection, feature display, confidence controls, reset, keyboard access, mobile width, and return-to-slide links (16 and 19).

## Medical evidence activity

`03-medical-evidence.html`, `medical-evidence.css`, and `medical-evidence.js` are
hand-authored sources. Reveal the image observation, current records, earlier
report, and example summary. Change the symptom-note date to demonstrate why
old symptoms cannot be presented as current. Previous/next/reset controls preserve
a consistent state; without JavaScript, all evidence and the default summary show.

The radiograph is a real published teaching image (see the asset credits). The
records are fictional and unrelated to its original patient. Summaries use fixed
authored rules: no MedGemma API call, inference, upload, or performance measurement
is involved. The return link opens slide 34. Browser checks should cover both note
dates, source links, reveal order, reset, and the no-JavaScript fallback.
