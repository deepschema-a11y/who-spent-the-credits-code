"""load_day.py - an idempotent daily load, shown on a dictionary table."""
def load(table, day, rows):
    table = {k: v for k, v in table.items() if k[0] != day}
    for platform, service, owner, usd in rows:
        key = (day, platform, service, owner)
        table[key] = table.get(key, 0) + usd
    return table

if __name__ == "__main__":
    t = load({}, "2026-11-02", [("snowflake", "ai_functions", "claims", 12.5)])
    t = load(t, "2026-11-02", [("snowflake", "ai_functions", "claims", 12.5)])
    print(sum(t.values()), len(t))
