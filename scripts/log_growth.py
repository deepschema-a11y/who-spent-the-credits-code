"""log_growth.py - gigabytes of request logs kept."""
def gigabytes(requests_per_day, kb_each, days_kept):
    return round(requests_per_day * kb_each * days_kept / 1_000_000, 1)

if __name__ == "__main__":
    for days in (7, 90, 730):
        print(days, gigabytes(200_000, 24, days))
