"""Small, entirely synthetic RNA-seq teaching examples; no DE model is fitted."""
import math
import statistics

SAMPLES = ['C1', 'C2', 'C3', 'T1', 'T2', 'T3']
CONDITIONS = ['Control'] * 3 + ['Treated'] * 3
# Mixed batches; biological samples are independent cultures, not paired donors.
BATCHES = ['A', 'B', 'A', 'B', 'A', 'B']
DEPTH_MULTIPLIERS = [1, 2, 1, 1, 2, 1]
BASE_COUNTS = {f'G{i:02}': [100 * i] * 6 for i in range(1, 8)}
BASE_COUNTS.update({
    'G08': [20, 22, 18, 80, 88, 72],
    'G09': [80, 88, 72, 20, 22, 18],
    'G10': [20, 22, 18, 20, 22, 198],
    'G11': [100, 102, 98, 120, 122, 118],
    'G12': [0, 1, 0, 1, 0, 2],
})
COUNTS = {g: [x * d for x, d in zip(row, DEPTH_MULTIPLIERS)]
          for g, row in BASE_COUNTS.items()}
# Hand-assigned probabilities for teaching BH and plot reading, NOT estimated
# from COUNTS, NOT DESeq2 output, and not evidence about real genes.
ILLUSTRATIVE_PVALUES = dict(zip(COUNTS, [.6, .7, .8, .9, .5, .4, .95,
                                        .0001, .0002, .08, .001, .2]))
COMPOSITION = {'A': [100, 100], 'B': [100, 100],
               'C': [100, 100], 'D': [100, 900]}


def validate_counts(counts):
    if not counts:
        raise ValueError('Provide at least one gene.')
    width = len(next(iter(counts.values())))
    if not width:
        raise ValueError('Provide at least one sample.')
    for row in counts.values():
        if len(row) != width or any(isinstance(x, bool) or not isinstance(x, (int, float))
                                   or not math.isfinite(x) or x < 0 or int(x) != x for x in row):
            raise ValueError('Use equal-length rows of nonnegative integer counts.')
    return width


def library_totals(counts):
    width = validate_counts(counts)
    return [sum(row[j] for row in counts.values()) for j in range(width)]


def cpm(counts):
    totals = library_totals(counts)
    return {g: [x / t * 1e6 if t else None for x, t in zip(row, totals)]
            for g, row in counts.items()}


def size_factors(counts):
    """Median of ratios over strictly positive rows, rescaled to sample 1 = 1.

    This restricted teaching rule follows the ratio method; it is not a complete
    implementation of DESeq2. No positive row means no estimate, not factor 1.
    """
    width = validate_counts(counts)
    usable = [row for row in counts.values() if all(x > 0 for x in row)]
    if not usable:
        raise ValueError('No gene is positive in every sample; ratio factors are undefined.')
    geo = [math.exp(sum(math.log(x) for x in row) / width) for row in usable]
    factors = [statistics.median(row[j] / gm for row, gm in zip(usable, geo))
               for j in range(width)]
    return [x / factors[0] for x in factors]


def normalize(counts, factors):
    width = validate_counts(counts)
    if len(factors) != width or any(not math.isfinite(x) or x <= 0 for x in factors):
        raise ValueError('One positive finite factor per sample is required.')
    return {g: [x / f for x, f in zip(row, factors)] for g, row in counts.items()}


def log2_fold_change(row):
    """Descriptive ratio of three treated and three control means; no model fit."""
    if len(row) != 6:
        raise ValueError('This example requires six values in C1,C2,C3,T1,T2,T3 order.')
    control, treated = statistics.mean(row[:3]), statistics.mean(row[3:])
    return math.log2(treated / control) if control > 0 and treated > 0 else None


def bh_adjust(pvalues):
    """BH adjustment over the entire supplied family; None stays missing."""
    if any(p is not None and (not math.isfinite(p) or not 0 <= p <= 1) for p in pvalues):
        raise ValueError('P-values must be in [0,1] or None.')
    order = sorted((i for i, p in enumerate(pvalues) if p is not None), key=lambda i: pvalues[i])
    out, previous, m = [None] * len(pvalues), 1., len(order)
    for rank in range(m, 0, -1):
        i = order[rank - 1]
        previous = min(previous, pvalues[i] * m / rank)
        out[i] = previous
    return out


def results_table(counts=COUNTS):
    normalized = normalize(counts, size_factors(counts))
    genes = list(counts)
    adjusted = bh_adjust([ILLUSTRATIVE_PVALUES[g] for g in genes])
    return [dict(gene=g, log2FC=log2_fold_change(normalized[g]),
                 pvalue=ILLUSTRATIVE_PVALUES[g], padj=q,
                 provenance='synthetic counts; hand-assigned p-values; BH over 12 genes')
            for g, q in zip(genes, adjusted)]


def select_results(results, alpha=.05, min_abs_lfc=1.):
    if not 0 <= alpha <= 1 or not math.isfinite(min_abs_lfc) or min_abs_lfc < 0:
        raise ValueError('Use alpha in [0,1] and a nonnegative effect threshold.')
    # Inclusive boundaries tolerate relative floating-point roundoff, not missing values.
    def at_most(a, b):
        return a <= b or math.isclose(a, b, rel_tol=1e-12, abs_tol=0.)
    return [r for r in results if r['padj'] is not None and r['log2FC'] is not None
            and at_most(r['padj'], alpha) and at_most(min_abs_lfc, abs(r['log2FC']))]
