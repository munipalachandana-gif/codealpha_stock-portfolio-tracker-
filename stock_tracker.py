
# CodeAlpha Python Programming Internship
# Task 2: Stock Portfolio Tracker

def stock_portfolio_tracker():

    # Hardcoded stock prices
    stock_prices = {
        "AAPL": 180,
        "TSLA": 250,
        "GOOGL": 140,
        "MSFT": 400,
        "AMZN": 170
    }

    portfolio = {}
    total_investment = 0

    print("===================================")
    print("       STOCK PORTFOLIO TRACKER")
    print("===================================")

    print("\nAvailable Stocks:")
    for stock, price in stock_prices.items():
        print(f"{stock}: ${price}")

    print("\nEnter your stock details.")
    print("Type 'done' when finished.")

    while True:
        stock_name = input("\nEnter stock name: ").upper().strip()

        if stock_name == "DONE":
            break

        if stock_name not in stock_prices:
            print("Invalid stock name. Please try again.")
            continue

        try:
            quantity = int(input("Enter quantity: "))

            if quantity <= 0:
                print("Quantity must be greater than zero.")
                continue

        except ValueError:
            print("Please enter a valid whole number.")
            continue

        portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity

    print("\n===================================")
    print("       PORTFOLIO SUMMARY")
    print("===================================")

    report = []
    report.append("STOCK PORTFOLIO SUMMARY")
    report.append("=======================")

    for stock, quantity in portfolio.items():
        investment = stock_prices[stock] * quantity
        total_investment += investment

        line = (
            f"{stock} | Quantity: {quantity} | "
            f"Price: ${stock_prices[stock]} | "
            f"Investment: ${investment}"
        )

        print(line)
        report.append(line)

    print("-----------------------------------")
    print(f"Total Investment Value: ${total_investment}")

    report.append("-----------------------------------")
    report.append(f"Total Investment Value: ${total_investment}")

    # Save the portfolio summary to a text file
    try:
        with open("portfolio_summary.txt", "w") as file:
            file.write("\n".join(report))

        print("\nPortfolio summary saved successfully!")
        print("File name: portfolio_summary.txt")

    except OSError:
        print("\nUnable to save the portfolio summary.")

    print("\nThank you for using Stock Portfolio Tracker!")


stock_portfolio_tracker()
