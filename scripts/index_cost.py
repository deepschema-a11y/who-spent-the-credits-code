"""index_cost.py - monthly serving cost of search indexes."""
def monthly(gb, credits_per_gb=6.3, usd=2.0):
    return round(gb * credits_per_gb * usd)

if __name__ == "__main__":
    for gb in (4, 35, 70):
        print(gb, monthly(gb))
