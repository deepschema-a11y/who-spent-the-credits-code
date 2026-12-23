"""spike.py - flag an hour far above its recent history."""
from statistics import median

def spike(history, now, factor=4, floor=5.0):
    base = median(history) if history else 0
    return now > max(floor, base * factor)

if __name__ == "__main__":
    print(spike([3, 4, 2, 5, 3], 6))
    print(spike([3, 4, 2, 5, 3], 41))
