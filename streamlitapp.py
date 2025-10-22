import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import warnings

warnings.filterwarnings("ignore")

# 🧭 Streamlit App Configuration
st.set_page_config(page_title="📊 Stock Market Analysis Dashboard", layout="wide")

# 🎯 App Title and Description
st.title("📈 Data-Driven Stock Analysis Dashboard")
st.markdown("Analyze volatility, cumulative returns, sector performance, correlation, and monthly trends of stocks.")

# 📂 Sidebar Upload Section
st.sidebar.header("📂 Upload Data")
stocks_file = st.sidebar.file_uploader("Upload Stocks_Data CSV", type=["csv"])
sector_file = st.sidebar.file_uploader("Upload Sector_data CSV", type=["csv"])

# ✅ Load Data (Uploaded or Default)
if stocks_file is not None and sector_file is not None:
    Stocks_Data = pd.read_csv(stocks_file)
    sector_data = pd.read_csv(sector_file)
elif stocks_file is None and sector_file is None:
    default_stock = "C:/Users/heart/OneDrive/Desktop/Stalin_DS/project_2/Stocks_Data.csv"
    default_sector = "C:/Users/heart/OneDrive/Desktop/Stalin_DS/project_2/Sector_data.csv"
    Stocks_Data = pd.read_csv(default_stock)
    sector_data = pd.read_csv(default_sector)
    st.sidebar.info("Using default local files.")
else:
    st.warning("⚠️ Please upload both Stocks_Data.csv and Sector_data.csv to proceed.")
    st.stop()

# 🧹 Data Preparation
Stocks_Data['Date'] = pd.to_datetime(Stocks_Data['Date'])
Stocks_Data['Daily_Return'] = Stocks_Data.groupby('Ticker')['Close'].pct_change()

# 🧭 Create Tabs for Each Visualization
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📊 Top 10 Most Volatile Stocks",
    "📈 Cumulative Return Over Time",
    "🏢 Sector-wise Performance",
    "🔗 Stock Price Correlation",
    "📅 Top 5 Gainers & Losers (Month-wise)"
])

# ---------------------------
# 📊 TAB 1 — Top 10 Most Volatile Stocks
# ---------------------------
with tab1:
    st.subheader("Top 10 Most Volatile Stocks (Past Year)")

    volatility = Stocks_Data.groupby('Ticker')['Daily_Return'].std().sort_values(ascending=False)
    top_10_volatile = volatility.head(10)

    fig, ax = plt.subplots(figsize=(10, 5))
    top_10_volatile.plot(kind='bar', ax=ax, color='orange')
    ax.set_title('Top 10 Most Volatile Stocks (Standard Deviation of Daily Returns)')
    ax.set_xlabel('Stock Ticker')
    ax.set_ylabel('Volatility')
    ax.tick_params(axis='x', rotation=45)
    st.pyplot(fig)

# ---------------------------
# 📈 TAB 2 — Cumulative Return Over Time
# ---------------------------
with tab2:
    st.subheader("Cumulative Return for Top 5 Performing Stocks Over Time")

    Stocks_Data['Cumulative_Return'] = (1 + Stocks_Data['Daily_Return']).groupby(Stocks_Data['Ticker']).cumprod() - 1

    latest_returns = Stocks_Data.groupby('Ticker').apply(
        lambda x: x.sort_values('Date').iloc[-1]['Cumulative_Return']
    )
    top_5_tickers = latest_returns.sort_values(ascending=False).head(5).index.tolist()

    fig, ax = plt.subplots(figsize=(12, 6))
    for ticker in top_5_tickers:
        ticker_data = Stocks_Data[Stocks_Data['Ticker'] == ticker].sort_values('Date')
        ax.plot(ticker_data['Date'], ticker_data['Cumulative_Return'], label=ticker)

    ax.set_title("Cumulative Return for Top 5 Performing Stocks Over Time")
    ax.set_xlabel("Date")
    ax.set_ylabel("Cumulative Return")
    ax.legend(title="Ticker")
    ax.grid(True)
    st.pyplot(fig)

# ---------------------------
# 🏢 TAB 3 — Sector-wise Performance
# ---------------------------
with tab3:
    st.subheader("Sector-wise Performance")

    sector_data.rename(columns={'COMPANY': 'Ticker'}, inplace=True)
    merged_data = pd.merge(Stocks_Data, sector_data, on='Ticker', how='inner')

    merged_data['Daily_Return'] = merged_data.groupby('Ticker')['Close'].pct_change()
    merged_data['Date'] = pd.to_datetime(merged_data['Date'])
    merged_data['Year'] = merged_data['Date'].dt.year

    yearly_returns = merged_data.groupby(['Ticker', 'Year'])['Daily_Return'].apply(lambda x: (1 + x).prod() - 1).reset_index()
    yearly_returns_with_sector = pd.merge(yearly_returns, sector_data, on='Ticker')
    average_sector_return = yearly_returns_with_sector.groupby('sector')['Daily_Return'].mean().reset_index()
    average_sector_return = average_sector_return.sort_values(by='Daily_Return', ascending=False)

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.bar(average_sector_return['sector'], average_sector_return['Daily_Return'], color='skyblue')
    ax.set_xlabel("Sector")
    ax.set_ylabel("Average Yearly Return")
    ax.set_title("Average Yearly Stock Return by Sector")
    ax.tick_params(axis='x', rotation=45)
    st.pyplot(fig)

# ---------------------------
# 🔗 TAB 4 — Stock Price Correlation
# ---------------------------
with tab4:
    st.subheader("Stock Price Correlation Heatmap")

    closing_prices = Stocks_Data.pivot(index='Date', columns='Ticker', values='Close')
    correlation_matrix = closing_prices.corr()

    fig, ax = plt.subplots(figsize=(10, 8))
    sns.heatmap(correlation_matrix, cmap='coolwarm', ax=ax)
    ax.set_title("Stock Price Correlation Heatmap")
    st.pyplot(fig)

# ---------------------------
# 📅 TAB 5 — Top 5 Gainers and Losers (Month-wise)
# ---------------------------
with tab5:
    st.subheader("Top 5 Gainers and Losers - Month-wise")

    merged_data = pd.merge(Stocks_Data, sector_data, on='Ticker', how='inner')
    merged_data['Date'] = pd.to_datetime(merged_data['Date'])
    merged_data['YearMonth'] = merged_data['Date'].dt.to_period('M')

    monthly_returns = merged_data.groupby(['Ticker', 'YearMonth'])['Close'].apply(lambda x: (x.iloc[-1] / x.iloc[0]) - 1).reset_index()
    months = monthly_returns['YearMonth'].astype(str).unique()

    selected_month = st.selectbox("Select Month:", months)
    month_data = monthly_returns[monthly_returns['YearMonth'].astype(str) == selected_month]

    top_gainers = month_data.sort_values(by='Close', ascending=False).head(5)
    top_losers = month_data.sort_values(by='Close', ascending=True).head(5)
    plot_data = pd.concat([top_gainers, top_losers])

    fig, ax = plt.subplots(figsize=(10, 5))
    colors = ['green' if val > 0 else 'red' for val in plot_data['Close']]
    ax.bar(plot_data['Ticker'], plot_data['Close'], color=colors)
    ax.set_ylabel('Monthly Return')
    ax.set_title(f'Top 5 Gainers and Losers - {selected_month}')
    ax.tick_params(axis='x', rotation=45)
    st.pyplot(fig)

