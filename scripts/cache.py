"""cache.py - reuse answers for identical input, model and prompt version."""
import hashlib

class Cache:
    def __init__(self):
        self.store, self.calls = {}, 0

    def ask(self, text, model="small", prompt="v1", fn=str.upper):
        key = hashlib.sha256(f"{model}|{prompt}|{text}".encode()).hexdigest()
        if key not in self.store:
            self.calls += 1
            self.store[key] = fn(text)
        return self.store[key]

if __name__ == "__main__":
    c = Cache()
    for q in ["late", "lost", "late", "late"]:
        c.ask(q)
    print(c.calls)
