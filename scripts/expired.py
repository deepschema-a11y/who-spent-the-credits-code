"""expired.py - resources past their end date."""
import datetime

def expired(resources, today):
    return [r for r, end in resources
            if end is None or datetime.date.fromisoformat(end) < today]

if __name__ == "__main__":
    items = [("search_poc", "2026-09-30"), ("ep_demo", None), ("claims_svc", "2027-06-30")]
    print(expired(items, datetime.date(2026, 12, 1)))
