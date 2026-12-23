"""session.py - tokens in one long session against several short ones."""
def session(turns, base=8000, growth=3000):
    return sum(base + growth * t for t in range(turns))

if __name__ == "__main__":
    print(session(40), 4 * session(10))
