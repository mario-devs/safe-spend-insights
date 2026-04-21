import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest

class SpendAnalyzer:
    def __init__(self, df):
        self.df = df

    def get_summary(self):
        # Filter for valid numeric spending
        spending_df = self.df[self.df['Amount_EUR'] < 0]
        income_df = self.df[self.df['Amount_EUR'] > 0]
        
        summary = {
            'Total_Spending': spending_df['Amount_EUR'].sum(),
            'Total_Income': income_df['Amount_EUR'].sum(),
            'Net_Savings': self.df['Amount_EUR'].sum(),
            'Category_Breakdown': spending_df.groupby('Category')['Amount_EUR'].sum().to_dict(),
            'Transaction_Count': len(self.df),
            'Average_Expense': spending_df['Amount_EUR'].mean() if not spending_df.empty else 0
        }
        return summary

    def get_advanced_insights(self, summary):
        """Generates data-driven financial advice."""
        insights = []
        
        # 1. Savings Rate Check
        income = summary['Total_Income']
        spend = abs(summary['Total_Spending'])
        if income > 0:
            rate = ((income - spend) / income) * 100
            if rate < 10:
                insights.append("Low Savings Rate: Your savings are below 10%. Consider the 50/30/20 rule.")
            elif rate > 30:
                insights.append("Strong Savings: You are saving over 30% of your income. Excellent liquidity.")
        
        # 2. Category Concentration
        cats = summary['Category_Breakdown']
        if cats:
            top_cat = min(cats, key=cats.get)
            top_amt = abs(cats[top_cat])
            concentration = (top_amt / spend) * 100 if spend > 0 else 0
            if concentration > 50:
                insights.append(f"High Concentration: {top_cat} accounts for {concentration:.1f}% of spending. Risk of single-sector inflation impact.")

        # 3. Frequency Analysis
        if len(self.df) > 0:
            daily_avg = spend / 30 # Rough monthly estimate
            insights.append(f"Velocity: Your average daily burn rate is €{daily_avg:.2f}.")
            
        return insights

    def detect_anomalies(self):
        if len(self.df) < 5:
            print("Note: Not enough data for meaningful anomaly detection.")
            return pd.DataFrame()
            
        data = self.df[['Amount_EUR']].copy()
        # Use a more robust contamination parameter
        model = IsolationForest(contamination='auto', random_state=42)
        self.df['Anomaly_Score'] = model.fit_predict(data)
        
        return self.df[self.df['Anomaly_Score'] == -1]
