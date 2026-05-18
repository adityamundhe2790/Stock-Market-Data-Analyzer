import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

print("Fetching Stock Data...")

ticker = "AAPL"

# Download Stock Data
df = yf.download(ticker, start="2022-01-01", end="2025-01-01")

# Save CSV
df.to_csv("data/stock_data.csv")

print(df.head())

# Daily Returns
df["Daily Return"] = df["Close"].pct_change()

# Moving Averages
df["MA20"] = df["Close"].rolling(window=20).mean()
df["MA50"] = df["Close"].rolling(window=50).mean()

# Volatility
volatility = df["Daily Return"].std()

print("\nVolatility:")
print(volatility)

# Highest and Lowest Prices
print("\nHighest Price:")
print(df["High"].max())

print("\nLowest Price:")
print(df["Low"].min())

# Closing Price Plot
plt.figure(figsize=(12,6))
plt.plot(df["Close"])
plt.title("Closing Price")
plt.savefig("outputs/closing_price.png")
plt.show()

# Moving Average Plot
plt.figure(figsize=(12,6))
plt.plot(df["Close"], label="Close")
plt.plot(df["MA20"], label="MA20")
plt.plot(df["MA50"], label="MA50")
plt.legend()
plt.title("Moving Averages")
plt.savefig("outputs/moving_average.png")
plt.show()

# Return Distribution
plt.figure(figsize=(10,5))
sns.histplot(df["Daily Return"].dropna(), bins=50)
plt.title("Daily Returns Distribution")
plt.savefig("outputs/daily_returns.png")
plt.show()

# Report
with open("reports/summary_report.txt", "w") as f:
    f.write(f"Stock Analysis Report for {ticker}\n")
    f.write(f"Volatility: {volatility}\n")

print("\nProject Completed Successfully")