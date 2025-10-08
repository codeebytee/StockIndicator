import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

# --- 1. Fetch Data ---
ticker_symbol = 'AAPL'
start_date = '2020-01-01'
end_date = '2025-09-30' # Use a recent date for end_date

# Fetch the data from Yahoo Finance
stock_data = yf.download(ticker_symbol, start=start_date, end=end_date)

# --- 2. Calculate Indicators ---

# Simple Moving Averages
stock_data['SMA50'] = stock_data['Close'].rolling(window=50).mean()
stock_data['SMA200'] = stock_data['Close'].rolling(window=200).mean()

# Volatility
stock_data['Daily_Return'] = stock_data['Close'].pct_change()
# Annualized volatility over a 30-day rolling window
stock_data['Volatility'] = stock_data['Daily_Return'].rolling(window=30).std() * (252**0.5)

# --- 3. Visualize Price and Moving Averages ---
plt.style.use('seaborn-v0_8-whitegrid') # Use a nice style for the plot
plt.figure(figsize=(14, 7))

plt.plot(stock_data['Close'], label='Close Price', alpha=0.8)
plt.plot(stock_data['SMA50'], label='50-Day SMA', linestyle='--')
plt.plot(stock_data['SMA200'], label='200-Day SMA', linestyle='--')

plt.title(f'{ticker_symbol} Stock Price with Moving Averages', fontsize=16)
plt.xlabel('Date', fontsize=12)
plt.ylabel('Price (USD)', fontsize=12)
plt.legend()
plt.show()

# --- 4. Visualize Volatility ---
plt.figure(figsize=(14, 7))
plt.plot(stock_data['Volatility'], label='30-Day Rolling Volatility', color='purple')
plt.title(f'{ticker_symbol} Annualized Volatility', fontsize=16)
plt.xlabel('Date', fontsize=12)
plt.ylabel('Volatility', fontsize=12)
plt.legend()
plt.show()