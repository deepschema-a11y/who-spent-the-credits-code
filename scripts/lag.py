"""lag.py - warehouse starts per day for a schedule, with a minimum charge."""
def daily_credits(interval_min, run_sec, credits_per_hour=1.0, minimum=60):
    runs = 24 * 60 // interval_min
    billed = max(run_sec, minimum)
    return round(runs * billed / 3600 * credits_per_hour, 2)

if __name__ == "__main__":
    for every in (1, 15, 60, 1440):
        print(every, daily_credits(every, 20))
