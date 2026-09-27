# Safe-Spend Insights

A local-first personal finance pipeline. It reads a bank statement, categorizes each transaction with a machine learning model, flags unusual spending, and writes an encrypted report, without sending any data to an external service.

## What it does

1. **Ingest.** `SmartIngestor` loads CSV or Excel statements and maps inconsistent column names (dates, amounts, merchant) onto a common schema.
2. **Categorize.** `MLCategorizer` trains a Random Forest on labelled transactions and predicts a category for each new one, using both the merchant name and the amount, so rent and a small service fee from the same payee are not lumped together.
3. **Preprocess.** `DataPreprocessor` cleans, engineers features and scales the data through a chained interface (`clean().feature_engineering().scale_features()`).
4. **Analyze.** `SpendAnalyzer` computes income, spending and savings rate, and flags outlier transactions with an Isolation Forest.
5. **Report and protect.** The pipeline records a SHA-256 fingerprint of the input statement in the report, renders charts, and encrypts every output file at rest with Fernet (AES-128-CBC with an HMAC-SHA256 integrity check) from the `cryptography` library.

## Project structure

```
src/
  ingestor.py        loading and column mapping
  ml_categorizer.py  Random Forest transaction categorizer
  preprocessor.py    cleaning and feature engineering
  analyzer.py        summary metrics and Isolation Forest anomalies
  visualizer.py      category and daily trend charts
  protector.py       Fernet encryption and decryption of reports
  generate_mock.py   synthetic statement generator for testing
  app.py             end-to-end pipeline
tests/
  test_pipeline.py   unit tests for ingestion, preprocessing and analysis
Dockerfile
```

## Getting started

```bash
git clone https://github.com/mario-devs/safe-spend-insights.git
cd safe-spend-insights
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

python src/generate_mock.py            # creates data/mock_statement.csv
python src/app.py                      # runs the pipeline on the mock data
python src/app.py path/to/statement.csv
pytest tests/
```

Each run writes to `results/audit_<timestamp>/`. The encryption key is created on first run as `vault.key` in the project root. It is excluded from Git and is needed to decrypt the reports.

### With Docker

```bash
docker build -t safe-spend-insights .
docker run --rm safe-spend-insights
```

## Design decisions

- **Local-first.** Statements, models and reports never leave the machine.
- **Isolation Forest** for anomalies, because it works without labelled examples of fraud or unusual spending.
- **Fernet** instead of hand-rolled AES, because it authenticates the ciphertext as well as encrypting it, so a tampered report fails to decrypt instead of producing garbage.
- **Synthetic data only.** The repository ships a generator rather than any real bank data.

## Tech stack

Python, Pandas, NumPy, Scikit-learn, Plotly, cryptography, pytest, Docker.

## Author

Mario Pérez Ramírez ([github.com/mario-devs](https://github.com/mario-devs))
