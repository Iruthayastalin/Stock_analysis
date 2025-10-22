# 📊 YAML Stock Data Extraction & Organization

### 🧠 Project Overview
This project automates the extraction and organization of stock market data stored in **YAML files** into structured **CSV files** for each stock ticker.

It reads monthly folders containing daily YAML files, parses and normalizes them, and exports clean, chronologically sorted CSVs — ready for data analysis or visualization in tools like **Pandas**, **Power BI**, or **Streamlit**.

---

## ⚙️ Features
✅ Reads and parses nested `.yaml` files from multiple folders (one per month)  
✅ Handles both **dictionary** and **list** YAML structures automatically  
✅ Extracts key fields like `Ticker`, `date`, `Open`, `Close`, `Volume`, etc.  
✅ Cleans and sorts data by date  
✅ Exports one CSV per stock ticker (e.g., `AAPL.csv`, `TSLA.csv`)  
✅ Error handling for malformed or missing YAML data  

---

## 📁 Project Structure


---

## 🧰 Requirements

Install the required Python libraries before running:

```bash
pip install pandas pyyaml

🚀 How to Run the Script
Place your YAML stock data inside the data/ folder, organized by months:

yaml

Extraction complete: 50 CSV files created in 'output_csv'
You can use the generated CSV files for:

📊 Stock trend analysis (in Pandas / Streamlit)

📈 Sector-wise performance dashboards

🧮 Time-series forecasting models

💾 SQL or Power BI ingestion

yaml

