"""bridge.py - walk from the usage table to the invoice."""
def bridge(table_usd, steps, invoice_usd):
    running, rows = table_usd, [("usage table", table_usd)]
    for name, amount in steps:
        running += amount
        rows.append((name, amount))
    rows.append(("unexplained", round(invoice_usd - running, 2)))
    return rows

if __name__ == "__main__":
    for r in bridge(38_900, [("contract discount", -3_100), ("storage", 2_400),
                             ("cloud VMs", 3_000), ("not yet loaded", 150)], 41_400):
        print(f"{r[0]:20s}{r[1]:>10,.0f}")
