"""surprises.py - the multipliers behind a surprising line item."""
def bill(rows, dup, runs, tokens, rate_per_million, unit_price):
    return round(rows * dup * runs * tokens / 1e6 * rate_per_million * unit_price, 2)

if __name__ == "__main__":
    base = dict(rows=200_000, dup=1, runs=1, tokens=800, rate_per_million=1.5, unit_price=2.0)
    print("intended       ", bill(**base))
    print("fan-out join   ", bill(**{**base, "dup": 3}))
    print("nightly rerun  ", bill(**{**base, "runs": 30}))
    print("whole document ", bill(**{**base, "tokens": 9000}))
