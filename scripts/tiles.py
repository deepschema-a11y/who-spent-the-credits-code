"""tiles.py - the four numbers from daily rows."""
import collections

def tiles(rows, budget, day, days, last_month_total):
    total = sum(u for _, _, u in rows)
    top = collections.Counter()
    for team, service, usd in rows:
        top[f"{team}/{service}"] += usd
    untagged = sum(u for t, _, u in rows if t == "untagged")
    return {"projected": round(total / day * days), "budget": budget,
            "change_at_pace": round(total / day * days - last_month_total),
            "top": top.most_common(3), "untagged": round(untagged / total, 3)}

if __name__ == "__main__":
    r = [("claims", "ai", 4200), ("routing", "serving", 1900), ("untagged", "wh", 600)]
    print(tiles(r, budget=30000, day=8, days=30, last_month_total=22000))
