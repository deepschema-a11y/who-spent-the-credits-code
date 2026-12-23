"""backoff.py - retry delays with a ceiling."""
def delays(attempts=6, base=1.0, cap=20.0):
    return [min(cap, base * 2 ** i) for i in range(attempts)]

if __name__ == "__main__":
    print(delays())
