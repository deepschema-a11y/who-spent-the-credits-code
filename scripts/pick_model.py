"""pick_model.py - cheapest model that meets the accuracy bar."""
def pick(results, bar):
    ok = [(cost, name) for name, acc, cost in results if acc >= bar]
    return min(ok)[1] if ok else None

if __name__ == "__main__":
    r = [("small", 0.91, 0.40), ("medium", 0.94, 1.60), ("large", 0.95, 7.50)]
    print(pick(r, 0.93), pick(r, 0.90), pick(r, 0.97))
