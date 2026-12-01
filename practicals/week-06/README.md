# Week 6 — RNA-seq notebook

- [Student exercise](exercise.ipynb)
- [Instructor explanations](solutions.ipynb)
- [Open student notebook in Colab](https://colab.research.google.com/github/vo-ya/etf_bioinformatics/blob/main/practicals/week-06/exercise.ipynb)

Use selected cells during the 120-minute lecture. Completing all edits and explanations is separate 60–90-minute practice. Save a personal copy, select a Python 3 CPU runtime, and run cells in order. Local Jupyter needs NumPy and Matplotlib; Colab supplies them. The notebook embeds all data and helpers and needs no repository clone or external dataset. If the GitHub copy is unavailable, download and upload the notebook to Colab.

Students inspect counts and metadata, compare normalization methods, plot replicates, recolour PCA by condition or batch, filter a volcano plot, and interpret a row-standardized heatmap. Cells are complete and runnable; students change parameters and write explanations. The instructor edition adds worked explanations to identical code. Save outputs and written answers, plus the exported CSV and volcano PNG from the printed temporary directory.

## Data and statistical scope

Twelve fictional genes describe three independent control cultures and three treated cultures, without donor pairing. Seven unchanged genes anchor the ratio normalization. Multipliers 1,2,1,1,2,1 introduce known sampling differences; batches are recorded but no batch effect is planted. A separate four-gene toy illustrates composition.

`counts.csv` and `samples.csv` export the embedded inputs. `illustrative_results.csv` contains descriptive log₂ ratios of normalized group means and **hand-assigned p-values**. It is not output from DESeq2 or any other fitted model. BH-adjusted values are computed over the entire 12-gene family before filtering. No real gene identities or functional annotations are implied. Independent samples and a suitable fitted analysis would be needed to draw conclusions from measured data.

## Authoring

Edit `rnaseq_examples.py` for data/calculations and `build_notebook.py` for tasks and explanations. Run:

```sh
python3 practicals/week-06/build_notebook.py
python3 -m unittest discover -s tests -p 'test_week06_practical.py'
```

The generator rebuilds both notebooks, the CSV exports, and `../../artifacts/week-06/results-data.js`. It does not overwrite local notebook work saved elsewhere. Tests check numerical examples, missing-value behavior, notebook schema, fresh execution, and consistency of exported/browser data. NumPy, Matplotlib, and nbformat are needed for verification.
