"""close.py - checks to pass before statements are sent."""
def checks(table, invoice_bridge_gap, untagged_share, days_loaded, days_in_month):
    problems = []
    if days_loaded < days_in_month:
        problems.append("days missing")
    if abs(invoice_bridge_gap) > 0.01 * table:
        problems.append("unexplained over 1 percent")
    if untagged_share > 0.05:
        problems.append("untagged over 5 percent")
    return problems or ["ready"]

if __name__ == "__main__":
    print(checks(38_900, 150, 0.06, 30, 30))
    print(checks(38_900, 150, 0.04, 30, 30))
