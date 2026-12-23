"""total_cost.py - model cost plus the time spent correcting."""
def total(model_usd, items, correction_rate, minutes_each=3, hourly=40):
    human = items * correction_rate * minutes_each / 60 * hourly
    return round(model_usd + human)

if __name__ == "__main__":
    print("large", total(1000, 20000, 0.05))
    print("small", total(300, 20000, 0.10))
