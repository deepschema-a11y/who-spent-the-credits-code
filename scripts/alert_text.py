"""alert_text.py - an alert a tired person can act on."""
def message(workload, today, usual, step):
    ratio = today / usual
    return (f"{workload}: {today:,.0f} USD today, usual {usual:,.0f} "
            f"({ratio:.1f}x). First step: {step}")

if __name__ == "__main__":
    print(message("claims/triage", 940, 210, "check row count of the input table"))
