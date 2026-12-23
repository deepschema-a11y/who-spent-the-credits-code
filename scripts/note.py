"""note.py - a three line summary for finance."""
def note(total, prior, cause, action):
    change = (total - prior) / prior
    return (f"Spend {total:,.0f} USD, {change:+.0%} on last month.\n"
            f"Main cause: {cause}.\nAction: {action}.")

if __name__ == "__main__":
    print(note(41_400, 30_000, "nightly job reclassified all history", "date filter added 3 Nov"))
