"""find_keys.py - look for strings shaped like provider keys."""
import re

PATTERN = re.compile(r"\b(sk|key)-[A-Za-z0-9_\-]{20,}\b")

def scan(text):
    return [m.group(0)[:6] + "..." for m in PATTERN.finditer(text)]

if __name__ == "__main__":
    print(scan("client = Client(api_key='sk-abcdefghijklmnopqrstuvwx')"))
