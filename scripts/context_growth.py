"""context_growth.py - tokens sent when every retry keeps the history."""
def total_tokens(steps, base=2000, added=400):
    return sum(base + added * i for i in range(steps))

if __name__ == "__main__":
    for n in (8, 80, 640):
        print(n, total_tokens(n))
