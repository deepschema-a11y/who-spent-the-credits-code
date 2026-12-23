"""by_segment.py - pass rate for each kind of case."""
def pass_rates(results):
    seen = {}
    for kind, passed in results:
        total, good = seen.get(kind, (0, 0))
        seen[kind] = (total + 1, good + int(passed))
    return {k: round(g / t, 2) for k, (t, g) in seen.items()}

if __name__ == "__main__":
    data = [("single", True)] * 95 + [("single", False)] * 5
    data += [("multi", True)] * 6 + [("multi", False)] * 6
    print(pass_rates(data))
