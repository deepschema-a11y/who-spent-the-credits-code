"""mode.py - choose a processing mode from the need."""
def mode(max_wait_seconds, items_per_day):
    if max_wait_seconds < 10:
        return "real time endpoint"
    if max_wait_seconds < 3600:
        return "micro batch every few minutes"
    return "nightly batch" if items_per_day > 100 else "scheduled job"

if __name__ == "__main__":
    for wait, n in [(2, 500), (900, 5000), (86400, 200000)]:
        print(wait, mode(wait, n))
