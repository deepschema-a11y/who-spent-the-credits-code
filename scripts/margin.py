"""margin.py - gross margin per customer for an AI feature."""
def margins(customers, cost_per_request):
    out = {}
    for name, price, requests in customers:
        cost = requests * cost_per_request
        out[name] = round((price - cost) / price, 2)
    return out

if __name__ == "__main__":
    print(margins([("acme", 500, 3000), ("bolt", 500, 30000), ("cirrus", 2000, 40000)], 0.02))
