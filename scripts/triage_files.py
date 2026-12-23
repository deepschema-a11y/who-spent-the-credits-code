"""triage_files.py - decide which files need a model to read them."""
def needs_model(chars_per_page, has_tables):
    if chars_per_page < 100:
        return "scan: use document model"
    return "layout model" if has_tables else "plain text library"

if __name__ == "__main__":
    for args in [(20, False), (2200, False), (1800, True)]:
        print(needs_model(*args))
