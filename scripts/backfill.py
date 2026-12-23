"""backfill.py - price a full reprocess before approving it."""
def price(rows, in_tok, out_tok, in_rate, out_rate, usd_per_unit):
    units = rows * (in_tok * in_rate + out_tok * out_rate) / 1e6
    return round(units * usd_per_unit, 2)

if __name__ == "__main__":
    print(price(8_000_000, 650, 25, 1.5, 7.5, 2.0))
