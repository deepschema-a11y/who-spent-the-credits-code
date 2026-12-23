"""orphans.py - services that billed money and have no owner on file."""
def orphans(billed, registry):
    return sorted([(n, usd) for n, usd in billed.items() if n not in registry], key=lambda x: -x[1])

if __name__ == "__main__":
    print(orphans({"claims-triage": 900, "notes-search": 410, "test-agent": 275},
                  {"claims-triage", "notes-search"}))
