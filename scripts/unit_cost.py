"""unit_cost.py - cost per thousand items, by job."""
def per_thousand(jobs):
    return {n: round(usd / items * 1000, 3) for n, usd, items in jobs}

if __name__ == "__main__":
    print(per_thousand([("triage", 41.0, 52_000), ("notes", 300.0, 61_000)]))
