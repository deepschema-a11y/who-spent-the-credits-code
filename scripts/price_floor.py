"""price_floor.py - lowest price per use that keeps a target margin."""
def floor_price(cost_per_use, margin=0.7, buffer=0.3):
    return round(cost_per_use * (1 + buffer) / (1 - margin), 4)

if __name__ == "__main__":
    print(floor_price(0.004))
    print(floor_price(0.004, margin=0.5, buffer=0.1))
