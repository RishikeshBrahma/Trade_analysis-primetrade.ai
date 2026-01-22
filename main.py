import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
os.chdir(BASE_DIR)

print("\n--- TRADER BEHAVIOR ANALYSIS STARTING ---")

def run_pipeline():
    
    if not os.path.exists('fear_greed_index.csv') or not os.path.exists('historical_data.csv'):
        print("ERROR: CSV files not found in the folder!")
        return

    print("Loading data...")
    sentiment = pd.read_csv('fear_greed_index.csv')
    trades = pd.read_csv('historical_data.csv')

    
    sentiment['date'] = pd.to_datetime(sentiment['date']).dt.date
    # Using dayfirst=True to handle the DD-MM-YYYY format in the trader data
    trades['date'] = pd.to_datetime(trades['Timestamp IST'], dayfirst=True, errors='coerce').dt.date
    
    
    df = pd.merge(trades, sentiment, on='date', how='inner')
    print(f"Total trades matched with sentiment: {len(df)}")

   
    df['mood'] = df['classification'].apply(
        lambda x: 'Fear' if 'Fear' in x else ('Greed' if 'Greed' in x else 'Neutral')
    )

    
    summary = df.groupby('classification')['Closed PnL'].agg(['mean', 'count']).reset_index()
    
    
    strategy = df.groupby(['mood', 'Side'])['Closed PnL'].mean().unstack()

   
    print("Generating charts...")
    plt.figure(figsize=(10, 6))
    sns.barplot(data=summary, x='classification', y='mean', palette='viridis')
    plt.title('Average PnL by Market Sentiment')
    plt.ylabel('Avg Profit/Loss ($)')
    plt.savefig('pnl_performance.png')

    plt.figure(figsize=(10, 6))
    strategy.plot(kind='bar', color=['#3498db', '#e74c3c'])
    plt.title('Buy vs Sell Strategy per Market Mood')
    plt.ylabel('Average PnL ($)')
    plt.tight_layout()
    plt.savefig('strategy_insight.png')

    
    summary.to_csv('trader_insights_report.csv', index=False)
    print("\n--- SUCCESS! ---")
    print(f"1. Data saved to: trader_insights_report.csv")
    print(f"2. Charts saved as: pnl_performance.png and strategy_insight.png")

if __name__ == "__main__":
    run_pipeline()