import pandas as pd
import random
import os
from datetime import datetime, timedelta

def generate_mock_data(n_rows=250):
    start_date = datetime(2023, 1, 1)
    data = []
    
    # Define entities with typical amount ranges and labels
    # Format: (Name, Account, Avg_Amount, Category)
    patterns = [
        ("Albert Heijn", "NL88ABNA0400556677", -35.0, "Groceries"),
        ("Jumbo Supermarkt", "NL44INGB0002223334", -25.0, "Groceries"),
        ("NS Reizen", "NL12TRIO0300400500", -15.0, "Transport"),
        ("Basic-Fit", "NL10RABO0200300400", -29.99, "Health"),
        ("Zilveren Kruis", "NL15INGB0005554433", -110.0, "Health"),
        ("Tikkie (Beer)", "NL99RABO0111222333", -12.50, "Social"),
        ("Cafe de Post", "NL01INGB0000000000", -22.0, "Social"),
        ("Amazon.nl", "NL02ABNA0000000000", -45.0, "Leisure"),
        ("Netflix", "NL03ABNA0000000000", -15.99, "Leisure")
    ]

    for i in range(n_rows):
        current_date = start_date + timedelta(days=i % 365)
        
        # Fixed Monthly Logic
        if current_date.day == 1:
            # Rent: High amount to SSH
            data.append({"Date": current_date.strftime("%Y-%m-%d"), "Entity": "SSH Student Housing", 
                         "Amount_EUR": -512.50, "Category": "Rent"})
            # DUO: Monthly Income
            data.append({"Date": current_date.strftime("%Y-%m-%d"), "Entity": "DUO Studiefinanciering", 
                         "Amount_EUR": 1150.00, "Category": "Income"})
            continue
            
        # Amount-Dependent Logic: SSH Services (Laundry/Misc)
        if random.random() < 0.05: # Occasional small SSH charge
            data.append({"Date": current_date.strftime("%Y-%m-%d"), "Entity": "SSH Student Housing", 
                         "Amount_EUR": -round(random.uniform(5.0, 15.0), 2), "Category": "Services"})
        else:
            # Random pattern-based spending
            name, acc, avg_amt, cat = random.choice(patterns)
            # Add some variance to the amount
            amt = round(avg_amt + random.uniform(-10, 10), 2)
            data.append({"Date": current_date.strftime("%Y-%m-%d"), "Entity": name, 
                         "Amount_EUR": amt, "Category": cat})

    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_dir = os.path.join(base_dir, "data")
    os.makedirs(data_dir, exist_ok=True)
    output_path = os.path.join(data_dir, "mock_statement.csv")
    df = pd.DataFrame(data).sort_values(by="Date")
    df.to_csv(output_path, index=False)
    print(f"ML Training dataset generated with {len(df)} rows at {output_path}")

if __name__ == "__main__":
    generate_mock_data()
