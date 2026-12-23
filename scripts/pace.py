"""pace.py - projected month end from spend to date."""
def project(spent, day, days_in_month, budget):
    forecast = spent / day * days_in_month
    status = "over" if forecast > budget else "watch" if forecast > 0.85 * budget else "ok"
    return round(forecast), status

if __name__ == "__main__":
    for spent, day in [(900, 8), (1400, 8), (2100, 8)]:
        print(project(spent, day, 30, 5000))
