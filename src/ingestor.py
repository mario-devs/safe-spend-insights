import pandas as pd
import os
from config import COLUMN_PATTERNS, CATEGORY_KEYWORDS

class SmartIngestor:
    def __init__(self, file_path):
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")
        self.file_path = file_path
        self.is_excel = file_path.lower().endswith(('.xls', '.xlsx'))

    def _fuzzy_map_columns(self, columns):
        """Finds the best matching columns for Date, Amount, Entity and Category."""
        mapping = {}
        # Add Category to mapping patterns for training
        patterns_extended = COLUMN_PATTERNS.copy()
        patterns_extended['Category'] = ['category', 'categoría', 'label']
        
        for internal_name, patterns in patterns_extended.items():
            for col in columns:
                if str(col).lower().strip() in patterns:
                    mapping[col] = internal_name
                    break
        return mapping

    def load(self):
        """Generic loader that handles any bank format."""
        try:
            df = None
            if self.is_excel:
                for skip in range(6):
                    temp_df = pd.read_excel(self.file_path, skiprows=skip)
                    mapping = self._fuzzy_map_columns(temp_df.columns)
                    if 'Date' in mapping.values() and 'Amount_EUR' in mapping.values():
                        df = temp_df.rename(columns=mapping)
                        break
            else:
                for sep in [',', ';', '\t']:
                    temp_df = pd.read_csv(self.file_path, sep=sep)
                    mapping = self._fuzzy_map_columns(temp_df.columns)
                    if 'Date' in mapping.values() and 'Amount_EUR' in mapping.values():
                        df = temp_df.rename(columns=mapping)
                        break
            
            if df is None: return None

            # Keep necessary columns (including Category if it exists)
            needed = ['Date', 'Amount_EUR', 'Entity', 'Category']
            df = df[[c for c in needed if c in df.columns]].copy()
            
            # Cleaning
            df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
            if df['Amount_EUR'].dtype == 'O':
                df['Amount_EUR'] = df['Amount_EUR'].astype(str).str.replace('€', '').str.replace(',', '.').astype(float)
            
            return df.dropna(subset=['Date', 'Amount_EUR'])
        except Exception as e:
            print(f"SmartIngestor Error: {e}")
            return None

    def categorize(self, df):
        """Fallback rule-based categorization if ML is not used."""
        def get_cat(entity):
            entity_str = str(entity).lower()
            for cat, keywords in CATEGORY_KEYWORDS.items():
                if any(kw in entity_str for kw in keywords):
                    return cat
            return 'Other'
        if 'Category' not in df.columns:
            df['Category'] = df['Entity'].apply(get_cat)
        return df
