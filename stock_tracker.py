
# CodeAlpha Python Programming Internship
# Project 3: Stock Portfolio Tracker

# Predefined stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 400,
    "AMZN": 170
}

portfolio = {}

print("====================================")
print("       STOCK PORTFOLIO TRACKER")
print("====================================")

print("\nAvailable Stocks:")
for stock, price in stock_prices.items():
    print(f"{stock}: ${price}")

print("\nEnter your stock details.")
print("Type 'done' when finished.")

while True:
    stock = input("\nEnter stock symbol: ").upper().strip()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("Invalid stock symbol. Try again.")
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            continue

        portfolio[stock] = portfolio.get(stock, 0) + quantity

        print("Stock added successfully!")

    except ValueError:
        print("Please enter a valid whole number.")

# Display portfolio
print("\n========== YOUR PORTFOLIO ==========")

total_investment = 0

if not portfolio:
    print("No stocks added.")

else:
    for stock, quantity in portfolio.items():
        price = stock_prices[stock]
        value = price * quantity
        total_investment += value

        print(f"\nStock: {stock}")
        print(f"Quantity: {quantity}")
        print(f"Price per share: ${price}")
        print(f"Total value: ${value}")

    print("\n====================================")
    print(f"Total Investment Value: ${total_investment}")
    print("====================================")

print("\nThank you for using Stock Portfolio Tracker!")