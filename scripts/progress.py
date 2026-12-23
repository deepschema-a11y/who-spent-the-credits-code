"""progress.py - how much of the invoice the table explains."""
def coverage(table_usd, invoice_usd):
    share = table_usd / invoice_usd
    return round(share, 2), "good" if share >= 0.95 else "keep loading"

if __name__ == "__main__":
    print(coverage(31_000, 41_400))
    print(coverage(40_200, 41_400))
