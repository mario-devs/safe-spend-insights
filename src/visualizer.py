import plotly.express as px
import pandas as pd
import os

class DataVisualizer:
    def __init__(self, df, output_dir):
        self.df = df
        self.output_dir = output_dir
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)

    def plot_spending_by_category(self):
        # Filter for expenses
        spending_df = self.df[self.df['Amount_EUR'] < 0].copy()
        spending_df['Amount_EUR'] = spending_df['Amount_EUR'].abs()
        
        if spending_df.empty:
            return None

        fig = px.pie(spending_df, values='Amount_EUR', names='Category', 
                     title="Monthly Spending Breakdown",
                     hole=0.3)
        
        # Save as HTML and PNG
        html_path = os.path.join(self.output_dir, "category_spend.html")
        png_path = os.path.join(self.output_dir, "category_spend.png")
        
        fig.write_html(html_path)
        try:
            fig.write_image(png_path)
            print(f"Chart saved as PNG: {png_path}")
        except Exception as e:
            print(f"Note: Could not save PNG (requires kaleido): {e}")
            
        return png_path

    def plot_daily_trend(self):
        if self.df.empty:
            return None

        daily_df = self.df.groupby('Date')['Amount_EUR'].sum().reset_index()
        
        fig = px.line(daily_df, x='Date', y='Amount_EUR', 
                      title="Daily Cashflow Trend",
                      labels={'Amount_EUR': 'Net Amount (EUR)'})
        
        html_path = os.path.join(self.output_dir, "daily_trend.html")
        png_path = os.path.join(self.output_dir, "daily_trend.png")
        
        fig.write_html(html_path)
        try:
            fig.write_image(png_path)
            print(f"Trend saved as PNG: {png_path}")
        except Exception as e:
            print(f"Note: Could not save PNG: {e}")
            
        return png_path
