"""key_scan.py - find strings that look like secret keys in source."""
import re

PATTERNS = [r"sk-[A-Za-z0-9_-]{20,}", r"dapi[0-9a-f]{32}",
            r"(?i)(api[_-]?key|secret)\s*=\s*['\"][^'\"]{12,}['\"]"]

def scan(text):
    return [i + 1 for i, line in enumerate(text.splitlines())
            if any(re.search(p, line) for p in PATTERNS)]

if __name__ == "__main__":
    sample = "import os\nkey = os.environ['K']\napi_key = 'abcd1234abcd1234'\n"
    print(scan(sample))
