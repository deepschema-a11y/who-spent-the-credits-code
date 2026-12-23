"""shrink.py - cap what a tool returns to the agent."""
def shrink(rows, limit=20):
    return {"total": len(rows), "shown": rows[:limit], "truncated": len(rows) > limit}

if __name__ == "__main__":
    r = shrink(list(range(2000)))
    print(r["total"], len(r["shown"]), r["truncated"])
