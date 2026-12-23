"""rate_volume.py - split a change into calls, size and price."""
def split(a, b):
    """a, b = (calls, tokens per call, usd per token)"""
    vol = (b[0] - a[0]) * a[1] * a[2]
    size = b[0] * (b[1] - a[1]) * a[2]
    price = b[0] * b[1] * (b[2] - a[2])
    return {"calls": round(vol, 2), "size": round(size, 2), "price": round(price, 2)}

if __name__ == "__main__":
    print(split((100_000, 800, 3e-6), (110_000, 2400, 3e-6)))
