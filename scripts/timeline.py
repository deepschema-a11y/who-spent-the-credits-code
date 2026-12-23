"""timeline.py - order events from an incident."""
def timeline(events):
    return [f"{t} {what}" for t, what in sorted(events)]

if __name__ == "__main__":
    for line in timeline([("02:40", "alert received"), ("01:00", "job started"),
                          ("02:55", "task suspended"), ("03:30", "cause found")]):
        print(line)
