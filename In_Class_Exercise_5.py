import streamlit as st
import pandas as pd


# load stock info and data
ticker_info = pd.read_csv("ticker_info.csv")
stock_data = pd.read_csv("stock_data.csv", parse_dates=['Date'])

# extract S&P 100 tickers from ticker_info
# fill in the code below
tickers_100 = ticker_info['Ticker'].tolist()

# set page title
st.title("S&P 100 Stock Dashboard 📊")  

# Sidebar controls
# fill in the code below
with st.sidebar:
    # Header
    st.header("Sidebar Widgets")

    # Checkbox widget
    # fill in the code below
    show_sector = st.checkbox("Show Market Cap by Sector", value=True)

    # Multiselect widget
    # fill in the code below
    selected_tickers = st.multiselect("Select Stocks", options=tickers_100, default=['TSLA', 'NVDA', 'AAPL'])

    # Year range slider
    # fill in the code below
    selected_years = st.slider("Select Year Range", min_value=2020, max_value=2026, value=(2025, 2026), step=1)

# a bar chart that visualizes the market cap of S&P 100 stocks by sector
# fill in the code below
if show_sector:
    st.header("Market Cap by Sector")
    sector_data = ticker_info.groupby('Sector')['Market Cap (B)'].sum().sort_values(ascending=False)
    st.bar_chart(sector_data)

# display price and volme charts if stocks are selected; show error message otherwise
# fill in the code below
if selected_tickers:
    st.header("Stock Analysis")
    chart_data = stock_data.query(f"Date.dt.year <= {selected_years[1]} and Date.dt.year >= {selected_years[0]} and Ticker in {selected_tickers}")
 
    # Line chart for closing price
    st.subheader("Closing Prices")
    close_data = chart_data.pivot(index='Date', columns='Ticker', values='Close')
    st.line_chart(close_data)

    
    # Bar chart for volume
    st.subheader("Trading Volume")
    volume_data = chart_data.pivot(index='Date', columns='Ticker', values='Volume')
    st.bar_chart(volume_data)

# display the error message
# fill in the code below
else:
    st.error("Please select at least one stock!")
