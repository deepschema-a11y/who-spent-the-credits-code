"""forecast.py - three scenarios from drivers."""
def quarter(items, tokens, rate, price, fixed, growth):
    total = 0
    for month in range(3):
        n = items * (1 + growth) ** month
        total += n * tokens / 1e6 * rate * price + fixed
    return round(total)

if __name__ == "__main__":
    for name, g in [("flat", 0.0), ("expected", 0.08), ("high", 0.25)]:
        print(name, quarter(500_000, 900, 1.5, 2.0, 1100, g))
