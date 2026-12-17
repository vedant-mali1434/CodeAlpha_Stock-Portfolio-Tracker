
# Stock Portfolio Tracker

stock_prices = {
    "TCS": 3500,
    "INFOSYS": 1500,
    "RELIANCE": 2500,
    "WIPRO": 500,
    "HDFC": 1600
}

total_investment = 0

print("Welcome to Stock Portfolio Tracker!")

while True:
    stock_name = input("\nEnter stock name (or done): ").upper()

    if stock_name == "DONE":
        break

    if stock_name in stock_prices:
        quantity = int(input("Enter quantity: "))

        investment = stock_prices[stock_name] * quantity

        total_investment += investment

        print("Stock:", stock_name)
        print("Investment:", investment)

    else:
        print("Stock not found!")

print("\nTotal Investment:", total_investment)
print("Thank you!")
