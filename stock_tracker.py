# Stock Portfolio Tracker



stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "MSFT": 420,
    "AMZN": 190
}

portfolio = {}
total_value = 0

print("=== Stock Portfolio Tracker ===")

n = int(input("How many stocks do you want to add? "))

for i in range(n):
    stock = input("Enter stock symbol: ").upper()

    if stock in stock_prices:
        quantity = int(input("Enter quantity: "))

        portfolio[stock] = quantity

        investment = stock_prices[stock] * quantity
        total_value += investment

    else:
        print("Stock not found!")

print("\nPortfolio Summary")
print("-----------------")

for stock, quantity in portfolio.items():
    value = stock_prices[stock] * quantity
    print(f"{stock}: {quantity} shares × ${stock_prices[stock]} = ${value}")

print(f"\nTotal Investment Value = ${total_value}")

# Save portfolio to file
with open("portfolio.txt", "w") as file:
    file.write("Portfolio Summary\n")
    file.write("-----------------\n")

    for stock, quantity in portfolio.items():
        value = stock_prices[stock] * quantity
        file.write(
            f"{stock}: {quantity} shares × ${stock_prices[stock]} = ${value}\n"
        )

    file.write(f"\nTotal Investment Value = ${total_value}")

print("\nPortfolio saved to portfolio.txt")