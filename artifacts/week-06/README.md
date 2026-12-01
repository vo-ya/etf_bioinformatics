# Week 6 RNA-seq interactive tools

Three local, offline-capable activities accompany the [lesson](../../weeks/week-06.html) and [slides](../../presentations/week-06/index.html).

- [Normalization](01-normalization.html): edit four genes in two samples; compare CPM and a restricted median-of-ratios method. Zero library totals and unestimable factors remain undefined.
- [Multiple testing](02-fdr-simulator.html): independent null p-values are Uniform(0,1), alternatives are Beta(0.2,1). Compare unadjusted, BH, and Bonferroni rules for one seeded draw or mean FDP over 20 draws. This is not an RNA-seq power calculator.
- [Volcano explorer](03-volcano-explorer.html): inspect the notebook's 12 fictional genes and change inclusive adjusted-p and absolute-log₂FC cutoffs. P-values are hand-assigned; BH adjustment uses all 12 before filtering.

Controls work with keyboards. Tables and worked examples supplement plots. No responses are transmitted or saved. Without JavaScript, worked examples remain readable.

## Source and modifications

Adapted from `bioinformatis-web` at revision `fd22d8348aacc177e99fe67ee3d252ee59fc9306`:

- `artifacts/lecture-05/05-normalization.html`: reference-ratio calculation and composition comparison.
- `artifacts/lecture-06/04-fdr-simulator.html`: seeded simulation and multiple-testing comparison.
- `artifacts/lecture-06/01-volcano-explorer.html`: threshold-exploration activity.

The upstream material is Apache-2.0; retain the [license](../../third_party/bioinformatis-web-LICENSE) and [notices](../../THIRD_PARTY_NOTICES.md). These versions use a smaller shared dataset, local styles, strict count validation, explicit missing estimates, and corrected distinctions between a single draw's false discovery proportion (FDP) and its expected value, FDR. Study-like simulated presets were replaced with openly fictional gene IDs and supplied probabilities.

`rnaseq-core.js` contains pure calculations; `activities.js` binds controls. Edit `build_activities.py` to change page prose and rebuild with `python3 artifacts/week-06/build_activities.py`. The notebook generator writes `results-data.js`; do not edit its values independently. Check calculations with `node tests/test_week06_tools.js` and links/syntax with `python3 scripts/check_pilot.py`. Browser checks are separate.
