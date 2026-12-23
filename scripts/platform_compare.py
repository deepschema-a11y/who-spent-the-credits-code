"""platform_compare.py - cost per thousand items with all parts included."""
def per_thousand(option, items):
    total = option["model"] + option["compute"] + option["transfer"]
    return round(total / items * 1000, 2)

if __name__ == "__main__":
    a = {"model": 9.0, "compute": 3.5, "transfer": 0.0}
    b = {"model": 7.0, "compute": 2.0, "transfer": 4.5}
    print(per_thousand(a, 5000), per_thousand(b, 5000))
