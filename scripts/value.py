"""value.py - monthly net value of an automated task."""
def net(items, minutes_saved, hourly, check_share, check_minutes, run_cost):
    saved = items * minutes_saved / 60 * hourly
    checking = items * check_share * check_minutes / 60 * hourly
    return {"saved": round(saved), "checking": round(checking), "run": run_cost,
            "net": round(saved - checking - run_cost)}

if __name__ == "__main__":
    print(net(8000, 2.0, 30, 0.10, 3.0, 900))
    print(net(8000, 2.0, 30, 0.60, 3.0, 900))
