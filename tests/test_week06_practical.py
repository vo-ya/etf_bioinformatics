"""Numerical examples and standalone execution of the RNA-seq exercise."""
import contextlib
import csv
import importlib.util
import io
import json
import math
import os
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
HERE = ROOT / 'practicals/week-06'
spec = importlib.util.spec_from_file_location('week06_examples', HERE / 'rnaseq_examples.py')
ex = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ex)
os.environ.setdefault('MPLBACKEND', 'Agg')
os.environ.setdefault('XDG_CACHE_HOME', str(Path(tempfile.gettempdir()) / 'week06-cache'))
os.environ.setdefault('MPLCONFIGDIR', str(Path(tempfile.gettempdir()) / 'week06-mpl'))


class RNASeqTest(unittest.TestCase):
    def test_normalization_and_composition(self):
        self.assertEqual(ex.library_totals(ex.COUNTS), [3020,6070,3006,3041,6108,3208])
        for actual, expected in zip(ex.size_factors(ex.COUNTS), ex.DEPTH_MULTIPLIERS):
            self.assertAlmostEqual(actual, expected)
        normalized = ex.normalize(ex.COUNTS, ex.size_factors(ex.COUNTS))
        for g, row in normalized.items():
            for value, expected in zip(row, ex.BASE_COUNTS[g]):
                self.assertAlmostEqual(value, expected)
        self.assertAlmostEqual(ex.cpm(ex.COMPOSITION)['A'][1], 100/1200*1e6)
        self.assertEqual(ex.size_factors(ex.COMPOSITION), [1,1])
        self.assertEqual(ex.size_factors({'A':[100,200], 'B':[40,80]}), [1,2])
        self.assertAlmostEqual(ex.log2_fold_change(normalized['G08']), 2)
        self.assertAlmostEqual(ex.log2_fold_change(normalized['G10']), 2)

    def test_missing_and_invalid_inputs(self):
        self.assertIsNone(ex.cpm({'A':[0,3]})['A'][0])
        self.assertIsNone(ex.log2_fold_change([0,0,0,1,2,3]))
        with self.assertRaises(ValueError): ex.size_factors({'A':[0,3], 'B':[2,0]})
        for counts in [{}, {'A':[]}, {'A':[-1,2]}, {'A':[1.5,2]}, {'A':[1,2],'B':[3]}, {'A':[True,2]}, {'A':[math.nan,1]}]:
            with self.subTest(counts=counts), self.assertRaises(ValueError): ex.validate_counts(counts)
        with self.assertRaises(ValueError): ex.normalize(ex.COUNTS,[0]*6)
        with self.assertRaises(ValueError): ex.bh_adjust([-.01])

    def test_bh_and_selection(self):
        for actual, expected in zip(ex.bh_adjust([.001,.008,.04,.05,.2,.5]), [.006,.024,.075,.075,.24,.5]):
            self.assertAlmostEqual(actual, expected)
        self.assertEqual(ex.bh_adjust([None,.01,.01,1]), [None,.015,.015,1])
        self.assertEqual(ex.bh_adjust([]), [])
        results=ex.results_table()
        self.assertEqual([r['gene'] for r in ex.select_results(results)], ['G08','G09'])
        self.assertEqual([r['gene'] for r in ex.select_results(results,min_abs_lfc=0)], ['G08','G09','G11'])
        self.assertEqual(ex.select_results([{'padj':.05,'log2FC':1}],.05,1), [{'padj':.05,'log2FC':1}])
        self.assertEqual([r['gene'] for r in ex.select_results(results,.25,2)], ['G08','G09','G10'])
        self.assertEqual([r['gene'] for r in ex.select_results(results,.0012,2)], ['G08','G09'])
        self.assertEqual(ex.select_results([{'padj':1e-16,'log2FC':1}],0,1), [])
        self.assertEqual(ex.select_results([{'padj':.05,'log2FC':.999}],.05,1), [])

    def test_exports_match_embedded_and_browser_data(self):
        with (HERE/'counts.csv').open() as f:
            data=list(csv.reader(f))
        self.assertEqual(data[0], ['gene']+ex.SAMPLES)
        self.assertEqual({r[0]:list(map(int,r[1:])) for r in data[1:]}, ex.COUNTS)
        with (HERE/'samples.csv').open() as f: metadata=list(csv.DictReader(f))
        self.assertEqual([r['sample'] for r in metadata],ex.SAMPLES)
        self.assertEqual([r['condition'] for r in metadata],ex.CONDITIONS)
        js=(ROOT/'artifacts/week-06/results-data.js').read_text()
        self.assertEqual(json.loads(js.split('window.RNA_RESULTS = ')[1].rstrip(';\n')),ex.results_table())
        with (HERE/'illustrative_results.csv').open() as f: rows=list(csv.DictReader(f))
        for row, expected in zip(rows,ex.results_table()):
            self.assertEqual(row['gene'],expected['gene'])
            for key in ['log2FC','pvalue','padj']:self.assertAlmostEqual(float(row[key]),expected[key])

    def test_notebooks_validate_and_run_without_repository_imports(self):
        import nbformat
        import matplotlib.pyplot as plt
        notebooks=[nbformat.read(HERE/name,as_version=4) for name in ['exercise.ipynb','solutions.ipynb']]
        for nb in notebooks:
            nbformat.validate(nb)
            self.assertTrue(nb.metadata.colab.name)
        code=[[c.source for c in nb.cells if c.cell_type=='code'] for nb in notebooks]
        self.assertEqual(code[0],code[1])
        # Identical student/instructor code is executed once from a fresh namespace.
        scope={'__name__':'__main__'}
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            for i,source in enumerate(code[0]):exec(compile(source,f'week06-cell-{i}','exec'),scope)
        self.assertEqual(scope['COUNTS'],ex.COUNTS)
        self.assertEqual([r['gene'] for r in scope['select_results'](scope['results'])],['G08','G09'])
        self.assertGreater((scope['output_dir']/'volcano.png').stat().st_size,1000)
        with (scope['output_dir']/'illustrative_results.csv').open() as f:self.assertEqual(len(list(csv.DictReader(f))),12)
        plt.close('all')


if __name__=='__main__':unittest.main()
