<p align="center"><a href="../README.md">Português</a> · <a href="README.en.md">English</a> · <a href="README.es.md">Español</a></p>

# Credit Risk Analyzer ♡

An educational data science project with an interactive credit risk simulator, logistic regression and a pink-and-black Streamlit interface.

**Disclaimer:** entirely synthetic data. No real customer or employer data was used. The probabilities and metrics are not valid for real credit decisions.

## Features

- Fictional income, debt-to-income ratio and late-payment scenarios.
- Interactive probability visualization.
- ROC curve, confusion matrix, accuracy, precision and recall.
- Preview and CSV export of 2,000 synthetic records.
- Automated model tests with GitHub Actions.

## Methodology and results

NumPy generates data with seed 42; the target is sampled from an arbitrary logistic relationship involving debt-to-income and late payments. Income alone is not a model feature. A stratified 75/25 train-test split is used. Scaling is fitted only on training data in a pipeline with logistic regression. Evaluation uses an illustrative threshold of 0.5.

| Metric | Local run |
|---|---:|
| Accuracy | 0.754 |
| ROC-AUC | 0.828 |
| Precision | 0.736 |
| Recall | 0.726 |

The test set contains 500 records. Confusion matrix: `[[210, 60], [63, 167]]` (true rows, predicted columns; order 0, 1). Library versions may cause small differences. These results only describe synthetic data.

## Run locally

Python 3.11 is recommended. From the repository root:

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Use a virtual environment. For Windows-specific instructions, see the [Portuguese README](../README.md). Run tests with `python -m pip install pytest` followed by `python -m pytest -q`.

## Project layout

- `app.py`: dashboard (Portuguese interface).
- `src/model.py`: synthetic data, training and simulation.
- `tests/`: automated model tests.
- `.streamlit/`: visual theme.
- `.github/workflows/`: continuous integration.

Deploy from the GitHub repository using [Streamlit Community Cloud](https://share.streamlit.io/) and `app.py` as the entry point. No API keys are required.

Next steps: public datasets, model comparisons, calibration, stability and more realistic validation, strictly for educational purposes.

References: [scikit-learn](https://scikit-learn.org/stable/modules/linear_model.html#logistic-regression) · [Streamlit](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app)

Amanda Borges · [GitHub](https://github.com/mandyborges)
