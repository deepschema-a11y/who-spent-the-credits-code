"""delta.py - which slices explain a change between two periods."""
def explain(before, after):
    keys = set(before) | set(after)
    rows = [(k, after.get(k, 0) - before.get(k, 0)) for k in keys]
    total = sum(d for _, d in rows)
    rows.sort(key=lambda r: -abs(r[1]))
    return total, [(k, d, round(d / total, 2) if total else 0) for k, d in rows]

if __name__ == "__main__":
    before = {"claims/ai": 900, "routing/serving": 1500, "platform/wh": 3100}
    after = {"claims/ai": 3000, "routing/serving": 1650, "platform/wh": 3000, "notes/search": 600}
    print(explain(before, after))
