"""sample_data.py - reproducible daily cost rows for testing."""
import random, csv, io, datetime

def rows(days=30, seed=11):
    rng = random.Random(seed)
    services = [("claims", "ai_functions", 120), ("routing", "serving", 70),
                ("platform", "warehouse", 200), ("untagged", "ai_functions", 15)]
    start = datetime.date(2026, 11, 1)
    for d in range(days):
        for owner, service, base in services:
            spike = 4 if (owner == "claims" and d in (20, 21)) else 1
            yield {"date": str(start + datetime.timedelta(d)), "owner": owner,
                   "service": service, "usd": round(base * spike * rng.uniform(0.8, 1.2), 2)}

if __name__ == "__main__":
    buf = io.StringIO()
    w = csv.DictWriter(buf, ["date", "owner", "service", "usd"])
    w.writeheader()
    w.writerows(rows())
    print(buf.getvalue()[:300])
