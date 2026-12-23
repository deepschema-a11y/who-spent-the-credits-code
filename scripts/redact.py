"""redact.py - strip personal detail before sharing a usage row."""
import hashlib

def redact(row, keep=("usage_date", "service", "team", "usd")):
    out = {k: row[k] for k in keep if k in row}
    if "user" in row:
        out["user_ref"] = hashlib.sha256(row["user"].encode()).hexdigest()[:8]
    return out

if __name__ == "__main__":
    print(redact({"usage_date": "2026-11-02", "service": "ai", "team": "claims",
                  "usd": 4.2, "user": "ana@example.com", "query_text": "select ..."}))
