import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.utils import resample

class DataPreprocessor:
    def __init__(self, df):
        self.df = df.copy()

    def clean(self):
        # Fill missing values if any exist
        self.df['Amount_EUR'] = self.df['Amount_EUR'].fillna(0)
        self.df['Entity'] = self.df['Entity'].fillna('Unknown')
        
        # Make sure Date is in datetime format
        self.df['Date'] = pd.to_datetime(self.df['Date'])
        return self

    def feature_engineering(self):
        # Create extra columns to help the model see patterns
        self.df['DayOfWeek'] = self.df['Date'].dt.dayofweek
        self.df['DayOfMonth'] = self.df['Date'].dt.day
        self.df['IsWeekend'] = self.df['DayOfWeek'] >= 5
        
        # Also track absolute amount and if it is an expense
        self.df['Abs_Amount'] = self.df['Amount_EUR'].abs()
        self.df['IsExpense'] = self.df['Amount_EUR'] < 0
        
        return self

    def balance_data(self):
        # Upsample small categories like 'Social' so they are better represented
        if 'Category' not in self.df.columns: return self
        
        df_majority = self.df[self.df['Category'] != 'Social']
        df_minority = self.df[self.df['Category'] == 'Social']
        
        if len(df_minority) > 0:
            df_minority_upsampled = resample(df_minority, 
                                            replace=True, 
                                            n_samples=len(df_majority)//4, 
                                            random_state=42)
            self.df = pd.concat([df_majority, df_minority_upsampled])
        
        return self

    def scale_features(self):
        # Scaling numerical data helps the Isolation Forest model
        scaler = StandardScaler()
        self.df[['Scaled_Amount']] = scaler.fit_transform(self.df[['Abs_Amount']])
        return self.df
# Updated sample size for data balancing
