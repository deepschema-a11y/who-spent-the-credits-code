"""agenda.py - assemble review figures from the daily table."""
import collections

def review(rows):
    by_owner = collections.Counter()
    for owner, usd in rows:
        by_owner[owner] += usd
    total = sum(by_owner.values())
    return {"total": total, "untagged_share": round(by_owner.get("untagged", 0) / total, 3),
            "top": by_owner.most_common(3)}

if __name__ == "__main__":
    print(review([("claims", 3100), ("untagged", 900), ("routing", 1700), ("claims", 400), ("finance", 500)]))
