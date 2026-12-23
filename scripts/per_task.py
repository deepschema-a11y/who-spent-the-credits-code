"""per_task.py - cost per successful task."""
def per_success(runs):
    spent = sum(c for c, _ in runs)
    done = sum(1 for _, ok in runs if ok)
    return round(spent / done, 3) if done else None

if __name__ == "__main__":
    print(per_success([(0.10, True)] * 70 + [(0.45, False)] * 30))
