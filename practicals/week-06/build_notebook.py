"""Build standalone RNA-seq student/instructor notebooks and shared data files."""
from pathlib import Path
import json
import csv
import inspect
import rnaseq_examples as ex
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
CORE = (HERE / 'rnaseq_examples.py').read_text()
COLAB = 'https://colab.research.google.com/github/vo-ya/etf_bioinformatics/blob/main/practicals/week-06/exercise.ipynb'

def build(solution=False):
    cells=[]
    def add(kind,source):
        cells.append(dict(cell_type=kind,id=f'w06-{len(cells):02}',metadata={},source=inspect.cleandoc(source)+'\n',
                          **({'execution_count':None,'outputs':[]} if kind=='code' else {})))
    def md(s): add('markdown',s)
    def code(s): add('code',s)
    def answer(s): md(('**Instructor explanation:** '+s) if solution else '**Your explanation:** Write your prediction, what changed, and what the result does not establish.')
    md(f'''# Week 6 — RNA-seq: counts, comparisons, and conclusions
    {'Instructor edition' if solution else 'Student exercise'} · [Open student notebook in Colab]({COLAB})

    Use selected cells during the **120-minute lecture**. A break is additional.
    Completing all edits and written answers is separate **60–90-minute practice**.
    Save a personal copy. Use a Python 3 CPU runtime and run cells in order; after a
    restart, rerun setup and data before the tasks. No genome download or model installation.

    We compare three independently grown control cultures with three treated cultures.
    All genes, counts, and samples are synthetic. The supplied p-values are
    **hand-assigned for teaching**, not estimated from the counts and not DESeq2 output.
    We calculate BH-adjusted values from those supplied numbers. They cannot support
    biological claims. The central task is interpreting an analysis, not fitting a differential-expression model.
    ''')
    code('''import sys
    from pathlib import Path
    import csv
    import tempfile
    import numpy as np
    import matplotlib.pyplot as plt
    print('Python:', sys.version.split()[0], '| NumPy:', np.__version__)
    print('Synthetic teaching data; no differential-expression model is fitted.')
    output_dir = Path(tempfile.mkdtemp(prefix='week06_rnaseq_'))
    print('Exports will be written to:', output_dir)
    ''')
    md('''## 1. Inspect counts and sample identities · 10 minutes
    The setup below embeds every helper and dataset so the notebook runs alone.
    Rows are genes; columns must match the sample metadata exactly. Counts represent
    fragments assigned to genes in this toy. Two mates from one fragment do not
    create two independent biological observations.
    ''')
    code(CORE)
    code('''print('Sample / condition / preparation batch')
    for entry in zip(SAMPLES, CONDITIONS, BATCHES):
        print(entry)
    print('\t'.join(['Gene'] + SAMPLES))
    for gene, row in COUNTS.items():
        print(gene, *row, sep='\t')
    print('Library totals:', library_totals(COUNTS))
    ''')
    md('''**Task:** Compare G01 in C1 and C2. Its raw count doubles. Is a biological
    difference the only explanation? Explain why six columns are six biological
    samples in this design, rather than six sequencing runs of one sample.''')
    answer('G01 is 100 in C1 and 200 in C2. C2 has a planted sampling multiplier of two. The metadata describes six independent cultures. Resequencing one culture would not create another biological replicate.')
    md('''## 2. Change the denominator · 10–15 minutes
    The separate four-gene composition example contains all counted fragments in
    two tiny libraries. A, B, and C each stay at 100; D changes from 100 to 900.
    Predict how A’s counts per million (CPM) change before running the cell.
    ''')
    code('''composition = {g: row[:] for g, row in COMPOSITION.items()}
    changed_d = 900  # Try 100, 300, and 900.
    composition['D'][1] = changed_d
    print('Totals:', library_totals(composition))
    print('A raw counts:', composition['A'])
    print('A CPM:', cpm(composition)['A'])
    print('Ratio factors:', size_factors(composition))
    print('A ratio-normalized:', normalize(composition, size_factors(composition))['A'])
    ''')
    md('''**Task:** Record the totals and A’s CPM for D=100 and D=900. Explain which
    denominator changed. In this constructed example three genes form a stable
    majority; that assumption lets the median-of-ratios method resist D’s increase.''')
    answer('Totals change from 400/400 to 400/1200. A changes from 250,000/250,000 CPM to 250,000/83,333.3 CPM despite unchanged raw counts. Relative ratio factors remain 1/1. Relative measurements alone cannot establish absolute RNA molecules per cell.')
    md('''## 3. Normalize and inspect individual samples · 10–15 minutes
    The restricted helper uses genes positive in every sample, takes the geometric
    mean per gene, then the median of each sample’s ratios to those means. Factors
    are rescaled so C1=1. This is a teaching implementation, not the full DESeq2 pipeline.
    ''')
    code('''factors = size_factors(COUNTS)
    normalized = normalize(COUNTS, factors)
    print('Relative factors:', [round(x, 3) for x in factors])
    gene = 'G08'  # Compare G08, G10, G11, and G12.
    row = normalized[gene]
    print(gene, 'normalized counts:', [round(x, 2) for x in row])
    print('Descriptive log2(treated mean / control mean):', log2_fold_change(row))
    fig, ax = plt.subplots(figsize=(8, 3.5))
    ax.scatter(range(6), row, c=['#0d7377'] * 3 + ['#ad4936'] * 3, s=65)
    ax.set(xticks=range(6), xticklabels=SAMPLES, ylabel='Ratio-normalized count',
           title=f'{gene}: inspect all six samples')
    ax.set_ylim(bottom=0)
    fig.tight_layout(); plt.show()
    ''')
    md('''**Task:** G08 and G10 both have a control mean of 20 and a treated mean of
    80. Explain why the means alone conceal different support. Do not remove T3
    simply because it disagrees; propose a sample-quality or metadata check.''')
    answer('G08 treated values are 80,88,72; G10 has 20,22,198. Both have log2FC=2, but G10’s mean is driven by T3. Inspect other genes, sample identity, quality metrics, and processing metadata before deciding whether any exclusion is justified. G12 illustrates fragile fold changes at very low counts.')
    md('''## 4. Explore sample relationships · 10–15 minutes
    PCA summarizes variation across samples. Here it uses log2(normalized count + 1),
    with each gene centered across samples and no per-gene variance scaling. This
    simple transform is for the toy; real analyses often use a variance-stabilizing
    transform. The sign of a principal component is arbitrary.
    ''')
    code('''genes = list(normalized)
    x = np.log2(np.array([normalized[g] for g in genes], dtype=float).T + 1)
    x_centered = x - x.mean(axis=0)
    u, singular, vt = np.linalg.svd(x_centered, full_matrices=False)
    scores = u[:, :2] * singular[:2]
    explained = singular**2 / np.sum(singular**2)
    colour_by = 'condition'  # Change to 'batch'.
    labels = CONDITIONS if colour_by == 'condition' else BATCHES
    palette = {'Control': '#0d7377', 'Treated': '#ad4936', 'A': '#325eaa', 'B': '#946018'}
    fig, ax = plt.subplots(figsize=(7, 4))
    for label in dict.fromkeys(labels):
        idx = [i for i, value in enumerate(labels) if value == label]
        ax.scatter(scores[idx, 0], scores[idx, 1], label=label, color=palette[label], s=65)
    for i, sample in enumerate(SAMPLES):
        offsets = [(6, 9), (6, 6), (-25, -10), (6, 8), (-24, -12), (6, 6)]
        ax.annotate(sample, scores[i], xytext=offsets[i], textcoords='offset points')
    ax.set(xlabel=f'PC1 ({explained[0]:.1%})', ylabel=f'PC2 ({explained[1]:.1%})',
           title=f'Synthetic sample PCA, coloured by {colour_by}')
    ax.legend(); fig.tight_layout(); plt.show()
    print('Sample coordinates:', dict(zip(SAMPLES, scores.round(3).tolist())))
    ''')
    md('''**Task:** Identify the treated sample that separates from the other two.
    Switch the colours to batch: this only changes labels, not coordinates. No
    batch effect was planted in these counts. Explain why a PCA separation cannot
    by itself prove that treatment caused a biological change. If all controls had
    batch A and all treated samples batch B, could those effects be separated?''')
    answer('T3 differs from T1/T2, driven in part by G10. PCA is descriptive and does not prove a cause or justify automatic sample removal. Perfect condition/batch confounding prevents their separate effects from being identified from this experiment. The supplied batches mix both conditions; none is a treatment-only batch.')
    md('''## 5. Read supplied results and adjust thresholds · 15–20 minutes
    The p-values below were chosen by hand to contrast effect size and statistical
    evidence. BH adjustment is real arithmetic over this complete 12-gene family;
    the probabilities are not outputs of a fitted RNA-seq model. Do not recalculate
    adjustment only on the rows that pass a volcano-plot filter. An estimated-effect
    filter does not test whether the true effect exceeds that threshold, and its
    subset does not automatically inherit the original BH FDR guarantee.
    ''')
    code('''results = results_table()
    alpha = 0.05       # Also try 0.001.
    min_abs_lfc = 1.0  # Also try 0.0 and 2.5.
    selected = select_results(results, alpha, min_abs_lfc)
    selected_ids = {r['gene'] for r in selected}
    print('Selected:', sorted(selected_ids))
    for r in results:
        print(r['gene'], 'log2FC=', round(r['log2FC'], 3), 'padj=', round(r['padj'], 4))
    fig, ax = plt.subplots(figsize=(8, 4.5))
    for r in results:
        if r['log2FC'] is None or r['padj'] is None:
            continue
        colour = '#ad4936' if r['gene'] in selected_ids else '#7b8997'
        y = -np.log10(max(r['padj'], 1e-12))
        ax.scatter(r['log2FC'], y, color=colour)
        if r['gene'] >= 'G08':
            ax.annotate(r['gene'], (r['log2FC'], y), xytext=(4, 4), textcoords='offset points', fontsize=10)
    ax.axvline(min_abs_lfc, color='#0d7377', linestyle='--')
    ax.axvline(-min_abs_lfc, color='#0d7377', linestyle='--')
    if alpha > 0:
        ax.axhline(-np.log10(alpha), color='#0d7377', linestyle='--')
    ax.set(xlabel='Descriptive log2 fold change: treated / control', ylabel='−log10(BH-adjusted p)',
           title='Illustrative results: p-values hand-assigned, not estimated')
    fig.tight_layout(); fig.savefig(output_dir / 'volcano.png', dpi=150); plt.show()
    ''')
    md('''**Task:** Record the gene list at (alpha=0.05, |log2FC|≥1), then remove the
    fold-change cutoff. Which small-change gene appears? Compare G08 and G10:
    identical fold changes do not imply identical adjusted p-values. Explain why
    an adjusted p-value is not the probability that one selected gene is false.''')
    answer('Defaults select G08 and G09 (padj=0.0012, log2FC=±2). Removing the fold-change threshold also selects G11 (log2FC≈0.263, padj=0.004). G10 has log2FC=2 and illustrative padj=0.24. These illustrate separate quantities; the counts did not generate the supplied probabilities. Under its assumptions, BH controls the expected false discovery proportion across repeated analyses, not each gene’s probability of being false.')
    md('''## 6. Read a heatmap and save your interpretation · 10–15 minutes
    A row-standardized heatmap compares each gene with its own average. Its colours
    do not compare absolute abundance across different genes. Constant rows have
    zero variation and are shown as zero after standardization.
    ''')
    code('''heat_genes = ['G08', 'G09', 'G10', 'G11', 'G12']
    h = np.log2(np.array([normalized[g] for g in heat_genes]) + 1)
    spread = h.std(axis=1, keepdims=True)
    z = np.divide(h - h.mean(axis=1, keepdims=True), spread,
                  out=np.zeros_like(h), where=spread > 0)
    fig, ax = plt.subplots(figsize=(8, 4))
    im = ax.imshow(z, cmap='RdBu_r', vmin=-2, vmax=2, aspect='auto')
    ax.set(xticks=range(6), xticklabels=SAMPLES, yticks=range(len(heat_genes)), yticklabels=heat_genes,
           title='Row-standardized log2(normalized count + 1)')
    fig.colorbar(im, ax=ax, label='Within-gene z-score'); fig.tight_layout(); plt.show()
    with (output_dir / 'illustrative_results.csv').open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=list(results[0]))
        writer.writeheader(); writer.writerows(results)
    print('Saved volcano.png and illustrative_results.csv in', output_dir)
    ''')
    md('''**Final explanation:** Choose G08 or G10. Describe the six observations,
    descriptive fold change, and the limitation of the supplied statistical values.
    Name one follow-up observation that could test a biological explanation in a
    real experiment. Save your notebook with outputs and answers. In Colab, use
    the Files pane to navigate to the printed output directory under /tmp and
    download the exported CSV/PNG before the runtime closes.
    ''')
    answer('For G08, treated counts are consistently higher in this toy; G10’s mean is dominated by one treated sample. No real biological inference follows from fictional genes and hand-assigned p-values. A real follow-up could measure the candidate RNA in new independent samples; a protein-function claim additionally requires an appropriate protein or activity assay.')
    md('''## References and limits
    [DESeq2 documentation](https://bioconductor.org/packages/release/bioc/vignettes/DESeq2/inst/doc/DESeq2.html),
    [the DESeq2 paper](https://doi.org/10.1186/s13059-014-0550-8), and
    [experimental design](https://hbctraining.github.io/Intro-to-DGE/lessons/experimental_planning_considerations.html).
    Real DESeq2 analysis uses unnormalized counts, appropriate sample metadata and
    a statistical design; normalized counts or TPM are not substituted as its count
    input. We do not fit dispersions, calculate RNA-seq p-values, or infer functions.
    ''')
    return dict(cells=cells,metadata=dict(kernelspec=dict(display_name='Python 3',language='python',name='python3'),
                language_info=dict(name='python',version='3.11'),colab=dict(name='Week 6 RNA-seq'+(' — instructor' if solution else ''))),nbformat=4,nbformat_minor=5)

for solution,name in [(False,'exercise.ipynb'),(True,'solutions.ipynb')]:
    (HERE/name).write_text(json.dumps(build(solution),ensure_ascii=False,indent=1)+'\n')
with (HERE/'counts.csv').open('w',newline='') as f:
    w=csv.writer(f,lineterminator="\n");w.writerow(['gene']+ex.SAMPLES);w.writerows([[g]+row for g,row in ex.COUNTS.items()])
with (HERE/'samples.csv').open('w',newline='') as f:
    w=csv.writer(f,lineterminator="\n");w.writerow(['sample','condition','batch']);w.writerows(zip(ex.SAMPLES,ex.CONDITIONS,ex.BATCHES))
results=ex.results_table()
with (HERE/'illustrative_results.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(results[0]),lineterminator="\n");w.writeheader();w.writerows(results)
(ROOT/'artifacts/week-06/results-data.js').write_text('// Synthetic teaching results; see practicals/week-06/README.md.\nwindow.RNA_RESULTS = '+json.dumps(results)+';\n')
print('Wrote both notebooks, three CSVs, and browser results.')
