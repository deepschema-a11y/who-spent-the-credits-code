"""limit_from_history.py - a tokens per minute limit with headroom."""
def limit(samples, headroom=1.5, quantile=0.99):
    s = sorted(samples)
    q = s[min(len(s) - 1, int(quantile * len(s)))]
    return int(q * headroom)

if __name__ == "__main__":
    import random
    rng = random.Random(1)
    mins = [rng.randint(2000, 9000) for _ in range(5000)] + [400_000]
    print(limit(mins), max(mins))
