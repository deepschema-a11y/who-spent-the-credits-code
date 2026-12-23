"""run_rate.py - separate one-off spend from the recurring level."""
def split_run_rate(rows):
    recurring = sum(u for u, kind in rows if kind == "recurring")
    one_off = sum(u for u, kind in rows if kind == "one_off")
    return {"recurring": recurring, "one_off": one_off, "total": recurring + one_off}

if __name__ == "__main__":
    print(split_run_rate([(31_000, "recurring"), (10_200, "one_off"), (900, "recurring")]))
