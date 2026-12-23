"""top_k.py - cost per thousand questions at different passage counts."""
def cost(k, tokens_per_passage=350, base=400, out=250, in_rate=1.5, out_rate=7.5, unit=2.0):
    units = ((base + k * tokens_per_passage) * in_rate + out * out_rate) / 1e6
    return round(units * unit * 1000, 2)

if __name__ == "__main__":
    for k in (3, 5, 10, 20):
        print(k, cost(k))
