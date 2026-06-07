# 📈 Stock Portfolio Tracker

A simple Python-based Stock Portfolio Tracker that allows users to manage stock investments using predefined stock prices. The application calculates the total investment value and saves the portfolio details to text and CSV files.

## 🚀 Features

- Add multiple stocks to a portfolio
- Enter stock quantities
- Calculate investment value automatically
- Display a portfolio summary
- Save portfolio data to a `.txt` file
- Save portfolio data to a `.csv` file
- Uses Python dictionaries, loops, file handling, and basic arithmetic

## 🛠️ Technologies Used

- Python 3
- Dictionary
- Loops
- Conditional Statements
- File Handling
- CSV Module

## 📂 Project Structure

```text
CodeAlpha_Stock_Portfolio_Tracker/
│
├── stock_tracker.py
├── portfolio.txt
├── portfolio.csv
├── README.md
└── screenshots/
```

## ▶️ How to Run

1. Clone the repository:

```bash
git clone https://github.com/your-username/CodeAlpha_Stock_Portfolio_Tracker.git
```

2. Navigate to the project folder:

```bash
cd CodeAlpha_Stock_Portfolio_Tracker
```

3. Run the program:

```bash
python stock_tracker.py
```

## 📋 Available Stocks

| Stock Symbol | Price ($) |
|-------------|-----------|
| AAPL | 180 |
| TSLA | 250 |
| GOOGL | 150 |
| MSFT | 420 |
| AMZN | 190 |

## 💻 Sample Input

```text
How many stocks do you want to add? 2

Enter stock symbol: AAPL
Enter quantity: 5

Enter stock symbol: TSLA
Enter quantity: 2
```

## 📊 Sample Output

```text
Portfolio Summary
-----------------
AAPL: 5 shares × $180 = $900
TSLA: 2 shares × $250 = $500

Total Investment Value = $1400

Portfolio saved to portfolio.txt and portfolio.csv
```

## 📄 Generated Files

### portfolio.txt

```text
Portfolio Summary
-----------------
AAPL: 5 shares × $180 = $900
TSLA: 2 shares × $250 = $500

Total Investment Value = $1400
```

### portfolio.csv

| Stock | Quantity | Price | Value |
|---------|---------|---------|---------|
| AAPL | 5 | 180 | 900 |
| TSLA | 2 | 250 | 500 |

## 🎯 Learning Outcomes

Through this project, I learned:

- Python dictionaries
- User input handling
- Loops and conditions
- Basic arithmetic operations
- Text file handling
- CSV file creation
- Project documentation using Markdown
- Git and GitHub project management

## 👨‍💻 Author

Bhargavi

## 📜 License

This project is created for educational and internship purposes as part of the CodeAlpha Python Programming Internship.