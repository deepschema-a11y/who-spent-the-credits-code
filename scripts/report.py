"""report.py - a plain text weekly report."""
def render(total, prior, top, untagged):
    lines = [f"Week total: {total:,.0f} USD ({(total - prior) / prior:+.0%})",
             f"Untagged: {untagged:.0%}", "Top items:"]
    lines += [f"  {name}: {usd:,.0f}" for name, usd in top]
    return "\n".join(lines)

if __name__ == "__main__":
    print(render(10250, 9100, [("claims/ai", 3900), ("platform/wh", 3600)], 0.05))
