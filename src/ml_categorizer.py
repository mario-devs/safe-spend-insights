import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler

class MLCategorizer:
    def __init__(self):
        # Create a pipeline that processes text and numbers separately
        preprocessor = ColumnTransformer(
            transformers=[
                ('text', TfidfVectorizer(), 'Entity'),
                ('num', StandardScaler(), ['Amount_EUR'])
            ])
        
        self.model = Pipeline(steps=[
            ('preprocessor', preprocessor),
            ('classifier', RandomForestClassifier(n_estimators=100, random_state=42))
        ])

    def train(self, df):
        """Train the model on a labeled dataset (like our mock DB)."""
        if 'Category' not in df.columns:
            print("No category labels found for training. Skipping ML training.")
            return False
            
        print("Training ML Categorizer on historical data...")
        X = df[['Entity', 'Amount_EUR']]
        y = df['Category']
        self.model.fit(X, y)
        return True

    def predict(self, df):
        """Predict categories for new, unseen data."""
        X = df[['Entity', 'Amount_EUR']]
        df['Category'] = self.model.predict(X)
        return df
