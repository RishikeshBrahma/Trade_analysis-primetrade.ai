# 📊 Trader Behavior & Market Sentiment Analysis

### "Decoding the Crowd: When to Follow and When to Fade"

## 🚀 Project Overview
This project analyzes **211,000+ historical trades** from Hyperliquid against the **Bitcoin Fear & Greed Index** to uncover the relationship between market sentiment and trader profitability. 

The goal was to determine if specific market moods (Fear vs. Greed) create predictable patterns in trader performance, providing data-driven insights for smarter trading strategies.

## 🔑 Key Insights & Patterns
After processing the dataset, three critical behaviors emerged:

1.  **The "Greed Trap" (Contrarian Signal):**
    * During "Extreme Greed" phases (>75), **SELL** orders were overwhelmingly more profitable than BUY orders.
    * *Insight:* Smart money "fades" the crowd by taking profits when sentiment is euphoric.

2.  **The "Fear Opportunity":**
    * **BUY** orders placed during "Fear" phases (<40) showed a significantly higher average PnL compared to those placed during neutral or greedy phases.
    * *Insight:* "Buying the dip" is statistically supported by this dataset.

3.  **Win Rate vs. PnL:**
    * While "Extreme Greed" had high win rates (~89%), the *Average PnL per trade* for buyers dropped, suggesting that while trades are successful, the upside is limited compared to buying in fear.

---

## 📈 Visualizations

### 1. Market Mood Performance
*Average Profit/Loss (PnL) per sentiment category.*
![PnL Chart](pnl_performance.png)

### 2. Strategy Breakdown (The Alpha)
*Buy vs. Sell performance during different market moods.*
![Strategy Chart](strategy_insight.png)

---

## 🛠️ Tech Stack
* **Python 3.10+**
* **Pandas:** For high-performance data merging and aggregation.
* **Seaborn/Matplotlib:** For statistical data visualization.
* **OS/Sys:** For robust file handling and path management.

## 📂 Project Structure
```bash
├── main.py                     # The core analysis pipeline
├── fear_greed_index.csv        # Market sentiment source data
├── historical_data.csv         # Anonymized trader data (Hyperliquid)
├── trader_insights_report.csv  # Generated statistical summary (Output)
├── pnl_performance.png         # Generated Chart 1
├── strategy_insight.png        # Generated Chart 2
└── README.md                   # Project documentation