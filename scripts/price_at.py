"""price_at.py - the price in force on a given date."""
PRICES = [("2026-01-01", 2.60), ("2026-04-01", 2.00)]

def price_at(day, prices=PRICES):
    current = None
    for start, value in prices:
        if day >= start:
            current = value
    return current

if __name__ == "__main__":
    print(price_at("2026-03-15"), price_at("2026-06-01"), price_at("2025-12-31"))
