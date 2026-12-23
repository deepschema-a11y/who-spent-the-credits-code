"""assess.py - score the sixteen statements by group."""
def assess(scores):
    out = {}
    for group, values in scores.items():
        if len(values) != 4 or any(v not in (0, 1, 2) for v in values):
            raise ValueError(f"{group}: four scores of 0, 1 or 2")
        out[group] = sum(values)
    weakest = min(out, key=out.get)
    return out, sum(out.values()), weakest

if __name__ == "__main__":
    print(assess({"seeing": [2, 1, 1, 0], "limiting": [2, 0, 1, 0],
                  "spending": [1, 1, 0, 0], "deciding": [1, 0, 1, 1]}))
