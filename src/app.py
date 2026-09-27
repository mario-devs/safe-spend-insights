import hashlib
import os
import sys
from datetime import datetime
from ingestor import SmartIngestor
from preprocessor import DataPreprocessor
from analyzer import SpendAnalyzer
from visualizer import DataVisualizer
from protector import ReportProtector
from ml_categorizer import MLCategorizer

def sha256_of_file(path):
    """Return the SHA-256 fingerprint of the input statement."""
    digest = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()

def generate_markdown_report(summary, anomalies, insights, output_dir, file_name, fingerprint):
    income = summary['Total_Income']
    spending = abs(summary['Total_Spending'])
    savings_rate = ((income - spending) / income * 100) if income > 0 else 0

    report_content = f"""# Senior Financial Audit: {file_name}
**Report Generation Time:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

---

## 🛡️ 1. Analytics Engine Status
The audit was performed using local-first processing.
- **Categorization Logic:** Machine Learning (Random Forest)
- **Input Fingerprint (SHA-256):** `{fingerprint}`
- **Report Encryption:** Fernet (AES-128-CBC + HMAC-SHA256)
- **ML Engine:** Unsupervised Isolation Forest (Anomalies)
- **Transaction Depth:** {summary['Transaction_Count']} entries analyzed.

## 📊 2. Executive Metrics
| Metric | Value | Status |
| :--- | :--- | :--- |
| **Gross Monthly Income** | €{income:.2f} | Info |
| **Operating Expenses** | €{spending:.2f} | Cash-out |
| **Net Surplus/Deficit** | €{summary['Net_Savings']:.2f} | {"✅" if summary['Net_Savings'] > 0 else "🚨"} |
| **Capital Savings Rate** | {savings_rate:.1f}% | Performance |

## 🧠 3. Data-Driven Strategic Advice
Based on the analysis of your transaction patterns, here are the key insights:

"""
    for insight in insights:
        report_content += f"- **Insight:** {insight}\n"

    report_content += f"""
## 🚨 4. Anomaly Detection (High-Risk Items)
The following transactions were flagged as statistical outliers for manual review:

"""
    if not anomalies.empty:
        report_content += "| Date | Entity | Amount (EUR) | Status |\n| :--- | :--- | :--- | :--- |\n"
        for _, row in anomalies.iterrows():
            report_content += f"| {row['Date'].strftime('%Y-%m-%d')} | {row['Entity']} | €{abs(row['Amount_EUR']):.2f} | Check Verification |\n"
    else:
        report_content += "- No major anomalies detected in this dataset cycle.\n"

    report_content += f"""
## 📈 5. Visual Dashboard
The visual trends (PNG/HTML) are located in the parent folder. These charts provide a more granular breakdown of daily burn rates and category weights.

---
*Safe-Spend-Insights: Secure Intelligence for Personal Data Architecture*
"""
    report_path = os.path.join(output_dir, "audit_summary.md")
    with open(report_path, "w") as f:
        f.write(report_content)
    return report_path

def run_pipeline(file_path):
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    abs_file_path = os.path.abspath(file_path)
    file_name = os.path.basename(abs_file_path)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    result_folder = os.path.join(base_dir, "results", f"audit_{timestamp}")
    if not os.path.exists(result_folder):
        os.makedirs(result_folder)

    print(f"\n--- AUDIT START: {file_name} ---")
    fingerprint = sha256_of_file(abs_file_path)
    print(f"SHA-256: {fingerprint}")
    
    # 1. Bootstrapping ML Categorizer (Training)
    mock_db_path = os.path.join(base_dir, "data", "mock_statement.csv")
    ml_engine = MLCategorizer()
    if os.path.exists(mock_db_path):
        training_ingestor = SmartIngestor(mock_db_path)
        training_df = training_ingestor.load()
        ml_engine.train(training_df)
    
    # 2. Loading Target Audit Data
    ingestor = SmartIngestor(abs_file_path)
    df = ingestor.load()
    if df is None or df.empty:
        print("ERROR: Ingestion failed.")
        return

    # 3. Categorization using ML
    print("Categorizing transactions using Machine Learning...")
    df = ml_engine.predict(df)

    # 4. Data Science Pipeline
    preprocessor = DataPreprocessor(df)
    processed_df = (preprocessor.clean().feature_engineering().balance_data().scale_features())
    
    # 5. Analysis & Insights
    analyzer = SpendAnalyzer(processed_df)
    summary = analyzer.get_summary()
    insights = analyzer.get_advanced_insights(summary)
    anomalies = analyzer.detect_anomalies()

    # 6. Visuals
    viz = DataVisualizer(processed_df, result_folder)
    viz.plot_spending_by_category()
    viz.plot_daily_trend()

    # 7. Reporting & Security
    report_path = generate_markdown_report(summary, anomalies, insights, result_folder, file_name, fingerprint)
    vault_path = os.path.join(base_dir, "vault.key")
    protector = ReportProtector(key_path=vault_path)
    for f in ["category_spend.png", "daily_trend.png", "audit_summary.md"]:
        path = os.path.join(result_folder, f)
        if os.path.exists(path):
            protector.encrypt_file(path)

    print("\n" + "="*40)
    print(f"✅ REPORT COMPLETE: {result_folder}")
    print("="*40 + "\n")

if __name__ == "__main__":
    target_file = sys.argv[1] if len(sys.argv) > 1 else "data/mock_statement.csv"
    run_pipeline(target_file)

