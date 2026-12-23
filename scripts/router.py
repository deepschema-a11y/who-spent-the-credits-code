"""router.py - a transparent rule based router."""
def route(task, text):
    if task in ("classify", "extract") and len(text) < 4000:
        return "small"
    if task == "draft" or len(text) > 20000:
        return "large"
    return "medium"

if __name__ == "__main__":
    print(route("classify", "parcel damaged"), route("draft", "reply"), route("qa", "x" * 30000))
