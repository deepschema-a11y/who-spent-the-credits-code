"""roll_up.py - totals by organisation unit from account level rows."""
import collections

MAP = {"acc_eu": "europe", "acc_us": "americas", "ws_ml": "europe"}

def roll(rows):
    out = collections.Counter()
    for acc, usd in rows:
        out[MAP.get(acc, "unmapped")] += usd
    return dict(out)

if __name__ == "__main__":
    print(roll([("acc_eu", 900), ("acc_us", 1200), ("ws_ml", 300), ("acc_test", 75)]))
