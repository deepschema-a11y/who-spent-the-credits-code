"""token_cost.py - cost of one kind of call, in units and money."""
def cost(in_tokens, out_tokens, in_rate, out_rate, unit_price, calls=1):
    units = (in_tokens * in_rate + out_tokens * out_rate) / 1_000_000 * calls
    return round(units, 3), round(units * unit_price, 2)

if __name__ == "__main__":
    for label, i, o in [("classify", 600, 20), ("summarise", 3000, 400)]:
        print(label, cost(i, o, in_rate=1.5, out_rate=7.5, unit_price=2.00, calls=100_000))
