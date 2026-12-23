"""thresholds.py - alert and block levels from past monthly spend."""
from statistics import median

def levels(months, alert_margin=1.2, block_margin=1.8):
    base = median(months)
    return {"typical": base, "alert": round(base * alert_margin), "block": round(base * block_margin)}

if __name__ == "__main__":
    print(levels([4100, 3900, 4400, 7900, 4200, 4300]))
