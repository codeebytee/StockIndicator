# Stock Price & Volatility Analysis

A simple Python script to fetch, analyze, and visualize historical stock market data using the `yfinance` library.

## Description

This script retrieves historical stock data for a specified ticker from Yahoo Finance. It then calculates two key technical indicators:
1.  **Simple Moving Averages (SMA):** The 50-day and 200-day SMAs are calculated to help identify trends.
2.  **Rolling Volatility:** The 30-day annualized volatility is calculated to measure the price fluctuations of the stock over time.

Finally, it generates two separate plots to visualize the closing price with its moving averages and the rolling volatility.

## Features

-   Fetches historical stock data for any ticker available on Yahoo Finance.
-   Calculates 50-day and 200-day Simple Moving Averages.
-   Calculates 30-day rolling annualized volatility.
-   Visualizes the stock price and SMAs on one plot.
-   Visualizes the volatility on a second plot.
-   Easily customizable for different tickers and date ranges.

## Requirements

You will need Python 3 and the following libraries:

-   `yfinance`
-   `pandas`
-   `matplotlib`

## Installation

You can install the required libraries using pip:

```bash
pip install yfinance pandas matplotlib

##Instructions for the webpage
###warning :
 only Stocks listed in the US are valid
  The last Closing price is used for the record
        
###
 You can also download the dataset for each indicator in a CSV file.
