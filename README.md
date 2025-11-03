📈 NIFTY 50 Sector Momentum Analysis
Objective

This project identifies the top 3 performing sectors in the NIFTY 50 based on their recent 5-day price momentum. It dynamically fetches live data from the NSE India API, analyzes sector-wise performance, and ranks them by their average percentage change.

📊 Project Overview

Context: Understanding market momentum helps investors and traders spot strong-performing sectors.
This project automates the process using Python and public financial APIs.

🧩 Features

Dynamic Data Fetching

Fetches the list of NIFTY 50 companies and their details (Symbol, Company Name, Industry).

Retrieves the last 5 trading days’ historical stock data for each company using Yahoo Finance (yfinance).

Momentum Analysis

Calculates percentage price change over the last 5 trading sessions.

Groups stocks by their Industry (Sector).

Computes the average sector-wise momentum.

Results Output

Displays all sector average changes.

Prints Top 3 Performing Sectors ranked by momentum.

🛠️ Tech Stack

Language: Python

Libraries:

pandas for data analysis

requests for API calls

yfinance for stock price data

time for request control

📂 Project Structure
nifty50_momentum/
│
├── data_fetcher.py        # Fetches NIFTY 50 company list and historical data
├── analyzer.py            # Calculates and ranks sector-wise momentum
├── main.py                # Entry point to run the full pipeline
├── requirements.txt       # Required dependencies
└── README.md              # Project documentation

🚀 How to Run
1️⃣ Clone the Repository
git clone https://github.com/aman70216/Stock-Market-analysis.git
cd nifty50_momentum

2️⃣ Create a Virtual Environment
python -m venv venv
venv\Scripts\activate      # On Windows
# or
source venv/bin/activate   # On Mac/Linux

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Run the Project
python main.py

📤 Output Example
📊 Fetching NIFTY 50 data...
✅ Successfully fetched 50 symbols.

Analyzing 5-day momentum...

Top 3 Performing Sectors:
1. IT Services         +3.45%
2. Pharmaceuticals     +2.88%
3. Banking             +2.12%

🧠 Author

Aman Mishra
B.E. in Computer Engineering (2025)
📍 India