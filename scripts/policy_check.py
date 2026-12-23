"""policy_check.py - test a proposed workload against the policy."""
POLICY = {"tags": {"team", "product", "environment"}, "one_off": 500, "monthly": 2000}

def check(w, policy=POLICY):
    issues = []
    missing = policy["tags"] - set(w.get("tags", {}))
    if missing:
        issues.append("missing tags: " + ", ".join(sorted(missing)))
    if w.get("continuous") and not (w.get("owner") and w.get("end_date")):
        issues.append("continuous service needs owner and end date")
    limit = policy["monthly"] if w.get("continuous") else policy["one_off"]
    if w.get("estimate_usd", 0) > limit and not w.get("approved_by"):
        issues.append("needs approval")
    return issues or ["ok"]

if __name__ == "__main__":
    print(check({"tags": {"team": "claims"}, "estimate_usd": 900}))
    print(check({"tags": {"team": "a", "product": "b", "environment": "dev"},
                 "continuous": True, "estimate_usd": 100}))
