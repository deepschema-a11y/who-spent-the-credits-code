"""idle.py - services that cost money and have not been used lately."""
def idle(services, days=14):
    return [(n, m) for n, m, last in services if last is None or last > days]

if __name__ == "__main__":
    s = [("claims-search", 420, 2), ("poc-search", 310, 63), ("old-endpoint", 1900, None)]
    found = idle(s)
    print(found, sum(m for _, m in found))
