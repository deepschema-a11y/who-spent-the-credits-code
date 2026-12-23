"""unique_keys.py - fail a batch whose keys repeat."""
def check(rows, key="ticket_id"):
    seen, dupes = set(), []
    for r in rows:
        if r[key] in seen:
            dupes.append(r[key])
        seen.add(r[key])
    return dupes

if __name__ == "__main__":
    print(check([{"ticket_id": 1}, {"ticket_id": 2}, {"ticket_id": 1}]))
