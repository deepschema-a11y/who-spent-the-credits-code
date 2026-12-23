"""chunks.py - process in chunks and keep what succeeded."""
def process(items, done, size=3, fail_at=None):
    for i in range(0, len(items), size):
        chunk = [x for x in items[i:i + size] if x not in done]
        if fail_at in chunk:
            return done, "failed"
        done |= set(chunk)
    return done, "complete"

if __name__ == "__main__":
    done, state = process(list(range(10)), set(), fail_at=7)
    print(len(done), state)
    done, state = process(list(range(10)), done)
    print(len(done), state)
