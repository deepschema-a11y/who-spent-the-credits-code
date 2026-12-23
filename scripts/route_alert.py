"""route_alert.py - choose who hears about an alert."""
OWNERS = {"claims": "claims-oncall", "routing": "routing-oncall"}

def route(team, usd_over, fallback="platform-lead"):
    who = OWNERS.get(team, fallback)
    urgency = "page" if usd_over > 1000 else "message"
    return who, urgency

if __name__ == "__main__":
    print(route("claims", 120))
    print(route("routing", 2500))
    print(route("untagged", 300))
