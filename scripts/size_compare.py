"""size_compare.py - cost of one run at different sizes."""
def cost(runs):
    return {name: round(minutes / 60 * per_hour, 2) for name, minutes, per_hour in runs}

if __name__ == "__main__":
    print(cost([("small", 42, 4.0), ("medium", 22, 8.0), ("large", 19, 16.0)]))
