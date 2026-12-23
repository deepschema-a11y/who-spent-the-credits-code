"""assistant_estimate.py - monthly cost under three designs."""
def monthly(calls_per_day, in_tok, out_tok, in_rate, out_rate, usd=2.0, days=30):
    units = calls_per_day * (in_tok * in_rate + out_tok * out_rate) / 1e6
    return round(units * usd * days)

if __name__ == "__main__":
    print("summarise on every open, large", monthly(2700, 2400, 350, 1.5, 7.5))
    print("summarise once, large", monthly(900, 2400, 350, 1.5, 7.5))
    print("summarise once, small", monthly(900, 2400, 350, 0.2, 1.0))
