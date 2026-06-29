# 📈 CodeAlpha Stock Portfolio Tracker

A professional, industry-level command-line application to track and manage a simulated stock portfolio. Developed using Python, this project adheres to clean architecture, object-oriented programming (OOP), and PEP8 standards.

## ✨ Features
* **Real-time Tracking**: Monitor quantity, investment value, and total portfolio metrics.
* **Transaction Management**: Buy, sell, and edit quantities of over 20 predefined industry stocks (AAPL, MSFT, TSLA, etc.).
* **Advanced Metrics**: Automatically calculates Total Portfolio Value, Average Investment, Highest/Lowest Assets, and Unique Stocks count.
* **Export Engine**: Generate professional reports in `.txt` and `.csv` formats dynamically into a dedicated `reports/` directory.
* **Beautiful UI**: Interactive console UI powered by `colorama` and `tabulate` with ASCII banners and loading animations.
* **Robust Validation**: Comprehensive error handling to prevent application crashes from negative numbers or invalid symbols.

## 🛠️ Technologies Used
* **Python 3.8+**
* **Colorama** (Terminal styling)
* **Tabulate** (Data grid formatting)

## 📁 Folder Structure
```text
CodeAlpha_StockPortfolioTracker/
│
├── main.py              # Application entry point and menu routing
├── portfolio.py         # Portfolio OOP Class (Logic, Transactions)
├── stocks.py            # Predefined market data dictionaries
├── file_handler.py      # Logic for CSV and TXT report generation
├── utils.py             # UI helpers, animations, and input validation
├── reports/             # Auto-generated directory for saved files
├── requirements.txt     # Dependency list
├── README.md            # Documentation
└── LICENSE              # MIT License