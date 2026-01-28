import random

def generate_prices(days=30):
    prices = [100]
    for _ in range(days - 1):
        change = random.uniform(-2, 2)
        prices.append(round(prices[-1] + change, 2))
    return prices

def moving_average(prices, window):
    return [sum(prices[i-window:i]) / window if i >= window else None for i in range(len(prices))]

def ma_crossover_strategy(prices):
    short_ma = moving_average(prices, 3)
    long_ma = moving_average(prices, 7)

    cash, stock = 1000, 0

    for i in range(len(prices)):
        if short_ma[i] and long_ma[i]:
            if short_ma[i] > long_ma[i] and cash >= prices[i]:
                stock += cash // prices[i]
                cash %= prices[i]
            elif short_ma[i] < long_ma[i] and stock > 0:
                cash += stock * prices[i]
                stock = 0

    return cash + stock * prices[-1]

def buy_low_sell_high(prices):
    cash, stock = 1000, 0

    for i in range(1, len(prices)):
        if prices[i] < prices[i-1] and cash >= prices[i]:
            stock += cash // prices[i]
            cash %= prices[i]
        elif prices[i] > prices[i-1] and stock > 0:
            cash += stock * prices[i]
            stock = 0

    return cash + stock * prices[-1]

def random_trader(prices):
    cash, stock = 1000, 0

    for price in prices:
        action = random.choice(["buy", "sell", "hold"])
        if action == "buy" and cash >= price:
            stock += cash // price
            cash %= price
        elif action == "sell" and stock > 0:
            cash += stock * price
            stock = 0

    return cash + stock * prices[-1]

def main():
    prices = generate_prices()
    print("\nStock Prices:", prices)

    print("\nFinal Portfolio Value:")
    print("1. Moving Average Strategy:", round(ma_crossover_strategy(prices), 2))
    print("2. Buy Low Sell High:", round(buy_low_sell_high(prices), 2))
    print("3. Random Trader:", round(random_trader(prices), 2))

if __name__ == "__main__":
    main()
