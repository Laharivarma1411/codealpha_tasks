# Stock Portfolio Tracker

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 130,
    "MSFT": 300,
    "AMZN": 140
}

portfolio = {}
total_value = 0

print("📈 Welcome to Stock Portfolio Tracker!")
print("Available stocks:", ", ".join(stock_prices.keys()))

while True:
    stock = input("\nEnter stock symbol (or type 'done' to finish): ").upper()

    if stock == "DONE":
        break
    elif stock not in stock_prices:
        print("❌ Stock not found. Try again.")
        continue

    try:
        qty = int(input(f"Enter quantity of {stock}: "))
    except ValueError:
        print("⚠️ Please enter a valid number.")
        continue

    portfolio[stock] = portfolio.get(stock, 0) + qty
    total_value += stock_prices[stock] * qty
    print(f"Added {qty} shares of {stock} at ${stock_prices[stock]} each.")

# Display portfolio summary
print("\n📊 Portfolio Summary:")
for stock, qty in portfolio.items():
    value = stock_prices[stock] * qty
    print(f"{stock}: {qty} shares → ${value}")

print("\n💰 Total Investment Value: $", total_value)

# Optional: Save to file
save = input("\nDo you want to save portfolio to a file? (yes/no): ").lower()
if save == "yes":
    with open("portfolio.txt", "w") as file:
        file.write("Portfolio Summary:\n")
        for stock, qty in portfolio.items():
            value = stock_prices[stock] * qty
            file.write(f"{stock}: {qty} shares → ${value}\n")
        file.write(f"\nTotal Investment Value: ${total_value}\n")
    print("✅ Portfolio saved to portfolio.txt")
