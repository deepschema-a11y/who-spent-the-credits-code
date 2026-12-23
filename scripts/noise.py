"""noise.py - share of alerts that led to action, by rule."""
def precision(events):
    seen = {}
    for rule, acted in events:
        fired, useful = seen.get(rule, (0, 0))
        seen[rule] = (fired + 1, useful + int(acted))
    return {r: round(u / f, 2) for r, (f, u) in seen.items()}

if __name__ == "__main__":
    log = [("daily_spike", True)] * 6 + [("daily_spike", False)] * 2
    log += [("any_increase", True)] + [("any_increase", False)] * 19
    print(precision(log))
