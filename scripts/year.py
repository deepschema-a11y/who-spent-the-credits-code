"""year.py - spend, volume and unit cost a year apart."""
def change(before, after):
    return {k: f"{(after[k] - before[k]) / before[k]:+.0%}" for k in before}

if __name__ == "__main__":
    a = {"spend": 41_400, "claims": 24_000}
    b = {"spend": 55_100, "claims": 52_000}
    a["per_claim"], b["per_claim"] = a["spend"] / a["claims"], b["spend"] / b["claims"]
    print(change(a, b))
