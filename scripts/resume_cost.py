"""resume_cost.py - credits for many short runs against one batch."""
def credits(runs, seconds_each, per_hour=4, minimum=60, idle=60):
    billed = runs * (max(seconds_each, minimum) + idle)
    return round(billed / 3600 * per_hour, 2)

if __name__ == "__main__":
    print(credits(96, 15), credits(1, 96 * 15))
