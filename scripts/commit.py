"""commit.py - effective cost of a commitment under different usage."""
def pay(usage_list, commit_list, discount):
    covered = commit_list * (1 - discount)
    over = max(0, usage_list - commit_list) * (1 - discount)
    return round(covered + over)

if __name__ == "__main__":
    for used in (60_000, 100_000, 130_000):
        print(used, "on demand", used, "committed", pay(used, 100_000, 0.15))
