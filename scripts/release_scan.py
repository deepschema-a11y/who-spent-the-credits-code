"""release_scan.py - pick cost related lines from release notes."""
WORDS = ("cost", "billing", "budget", "usage", "credit", "dbu", "retire", "deprecat", "price")

def relevant(lines):
    return [l for l in lines if any(w in l.lower() for w in WORDS)]

if __name__ == "__main__":
    notes = ["New chart type in dashboards",
             "Budgets now support a new function",
             "Model X will be retired in June"]
    print(relevant(notes))
