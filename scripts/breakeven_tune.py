"""breakeven_tune.py - items per month needed for a tuned model to pay."""
def items_needed(fixed_monthly, big_per_1k, small_per_1k):
    saving = big_per_1k - small_per_1k
    return None if saving <= 0 else round(fixed_monthly / saving * 1000)

if __name__ == "__main__":
    print(items_needed(2000, 7.5, 0.6))
