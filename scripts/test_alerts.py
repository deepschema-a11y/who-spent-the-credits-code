"""test_alerts.py - are alert recipients still valid?"""
def stale(recipients, staff):
    return [r for r in recipients if r not in staff]

if __name__ == "__main__":
    print(stale(["meera@example.com", "gone@example.com"], {"meera@example.com"}))
