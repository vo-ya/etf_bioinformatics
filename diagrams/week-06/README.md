# Week 6 figures

`workflow.svg`, `composition.svg`, `replicates.svg`, `pca.svg`, `volcano.svg`, and `heatmap.svg` were created for this lesson. Numerical plots use the same synthetic data and transformations as the notebook. Volcano probabilities are hand-assigned teaching inputs; they are not fitted results.

`splicing.svg` adapts `bioinformatis-web/diagrams/lecture-05/01-splicing-isoforms.svg` at revision `fd22d8348aacc177e99fe67ee3d252ee59fc9306`, under [Apache-2.0](../../third_party/bioinformatis-web-LICENSE). The genomic-locus label was changed to identify a synthetic, unscaled gene. Text is enlarged and arbitrary intron/transcript lengths are removed for projection. The original design and exon/isoform illustration are retained.

Regenerate the six original figures with `python3 diagrams/week-06/build_diagrams.py` (NumPy and Matplotlib required). The splicing adaptation is a separately maintained SVG. PCA uses log₂(normalized counts + 1), gene centering without variance scaling, and SVD. Heatmap rows are standardized separately without clustering. The SVG text remains selectable.
