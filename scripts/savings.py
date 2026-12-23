"""savings.py - verified saving, only if quality held."""
def saving(before_unit, after_unit, volume, acc_before, acc_after, tolerance=0.01):
    if acc_before - acc_after > tolerance:
        return 0, "quality fell, not counted"
    return round((before_unit - after_unit) * volume), "counted"

if __name__ == "__main__":
    print(saving(4.9, 1.1, 61, 0.93, 0.925))
    print(saving(4.9, 0.4, 61, 0.93, 0.88))
