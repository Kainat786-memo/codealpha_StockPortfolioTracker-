# Stock Portfolio Tracker

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330,
    "AMZN": 145
}

print("Stock Portfolio Tracker")
print("-----------------------")

print("Available Stocks:")
for stock, price in stock_prices.items():
    print(stock, ":", "$" + str(price))

portfolio = {}
total_investment = 0

num = int(input("\nHow many different stocks do you want to buy? "))

for i in range(num):
    stock_name = input("Enter Stock Symbol: ").upper()

    if stock_name in stock_prices:
        quantity = int(input("Enter Quantity: "))
        portfolio[stock_name] = quantity
    else:
        print("Stock not found.")

print("\nPortfolio Summary")
print("-----------------------")

for stock, quantity in portfolio.items():
    price = stock_prices[stock]
    investment = price * quantity
    total_investment += investment

    print("Stock:", stock)
    print("Quantity:", quantity)
    print("Price per Share: $", price)
    print("Investment Value: $", investment)
    print()

print("Total Investment Value: $", total_investment)

choice = input("\nDo you want to save the report? (yes/no): ").lower()

if choice == "yes":
    with open("portfolio_report.txt", "w") as file:
        file.write("Stock Portfolio Report\n")
        file.write("----------------------\n")

        for stock, quantity in portfolio.items():
            price = stock_prices[stock]
            investment = price * quantity
            file.write(f"{stock}  Quantity: {quantity}  Price: ${price}  Investment: ${investment}\n")

        file.write("\n")
        file.write(f"Total Investment Value: ${total_investment}")

    print("Report saved successfully.")
else:
    print("Report was not saved.")

print("Program Finished.")