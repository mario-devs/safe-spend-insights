import pytest
import pandas as pd
import os
from src.ingestor import SmartIngestor
from src.preprocessor import DataPreprocessor
from src.analyzer import SpendAnalyzer

# Paths are now relative to the project root
DATA_PATH = "data/mock_statement.csv"

def test_mock_data_exists():
    assert os.path.exists(DATA_PATH)

def test_ingestor_load():
    ingestor = SmartIngestor(DATA_PATH)
    df = ingestor.load()
    assert isinstance(df, pd.DataFrame)
    assert not df.empty
    assert 'Amount_EUR' in df.columns

def test_preprocessor_clean():
    df = pd.DataFrame({
        'Date': ['2023-01-01'],
        'Amount_EUR': [None],
        'Entity': ['Test']
    })
    preprocessor = DataPreprocessor(df)
    clean_df = preprocessor.clean().df
    assert clean_df['Amount_EUR'].iloc[0] == 0

def test_analyzer_summary():
    df = pd.DataFrame({
        'Date': pd.to_datetime(['2023-01-01', '2023-01-02']),
        'Amount_EUR': [-10.0, 50.0],
        'Entity': ['Store', 'Salary'],
        'Category': ['Shopping', 'Income']
    })
    analyzer = SpendAnalyzer(df)
    summary = analyzer.get_summary()
    assert summary['Total_Spending'] == -10.0
    assert summary['Total_Income'] == 50.0
    assert summary['Net_Savings'] == 40.0
