"""preflight.py - estimate before calling, and refuse if too dear."""
def preflight(rows, avg_in, out, in_rate, out_rate, unit_price, limit_usd):
    units = rows * (avg_in * in_rate + out * out_rate) / 1e6
    usd = round(units * unit_price, 2)
    return usd <= limit_usd, usd

if __name__ == "__main__":
    print(preflight(5_000, 700, 30, 1.5, 7.5, 2.0, 50))
    print(preflight(2_000_000, 700, 30, 1.5, 7.5, 2.0, 50))
