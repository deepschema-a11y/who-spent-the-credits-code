"""page_budget.py - stop a parse run that exceeds its page budget."""
def plan(files, budget_pages):
    chosen, used = [], 0
    for name, pages in sorted(files, key=lambda f: f[1]):
        if used + pages <= budget_pages:
            chosen.append(name)
            used += pages
    skipped = [n for n, _ in files if n not in chosen]
    return used, skipped

if __name__ == "__main__":
    f = [("a.pdf", 3), ("b.pdf", 2), ("manual.pdf", 640), ("c.pdf", 5)]
    print(plan(f, 100))
