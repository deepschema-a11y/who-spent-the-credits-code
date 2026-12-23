"""weekend.py - share of the week an endpoint is actually busy."""
def busy_share(hours_per_day=10, days=5):
    return round(hours_per_day * days / 168, 2)

if __name__ == "__main__":
    print(busy_share(), round(2400 * (1 - busy_share())))
