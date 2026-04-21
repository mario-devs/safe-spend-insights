# Safe-Spend-Insights
**Local-First Secure Personal Finance Engine**

This is a data-engineering and security project designed to provide private financial insights. It follows a "local-first" philosophy where all data processing, including anomaly detection and visualization, happens on the user's local machine to ensure privacy.

## Features
- **Intelligent Categorization:** Uses a Random Forest classifier to categorize transactions based on both merchant name and transaction amount (e.g., distinguishing Rent from Service fees).
- **Unsupervised Anomaly Detection:** Uses Isolation Forest (Scikit-learn) to identify outlier transactions.
- **Data Integrity:** Generates SHA-256 fingerprints to verify bank statement authenticity.
- **At-Rest Security:** Encrypts generated reports with AES-256 for secure local storage.

## Project Structure
- `src/`: Core implementation files (Ingestor, Preprocessor, Analyzer).
- `data/`: Sample datasets (Dutch student profile included).
- `tests/`: Unit tests to ensure pipeline reliability.
- `reports/`: Secure storage for generated insights.
- `Dockerfile`: Containerization for consistent environments.

## Installation
1.  **Clone and set up environment:**
    ```bash
    git clone https://github.com/[your-username]/safe-spend-insights.git
    cd safe-spend-insights
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    ```

2.  **Generate a mock dataset (for testing):**
    ```bash
    python src/generate_mock.py
    ```

3.  **Run the full pipeline:**
    ```bash
    python src/app.py
    ```

4.  **Run tests:**
    ```bash
    pytest tests/
    ```

## Design Decisions
- **Isolation Forest:** Chosen for anomaly detection due to its effectiveness with unsupervised, high-dimensional data without needing extensive labeling.
- **AES-256 Encryption:** Implemented via the `cryptography` library to demonstrate data confidentiality at rest.
- **Method Chaining:** The preprocessor uses a builder-like pattern for better readability and maintainability.

---
*Developed as a project for secure data science and privacy engineering.*

 
