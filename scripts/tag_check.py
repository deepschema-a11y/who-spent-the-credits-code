"""tag_check.py - parse and validate a query tag."""
ALLOWED = {"team": {"claims", "routing", "finance", "platform"},
           "env": {"prod", "dev"}}

def parse(tag):
    return dict(p.split("=", 1) for p in tag.split(";") if "=" in p)

def problems(tag):
    d = parse(tag)
    out = [f"missing {k}" for k in ("team", "product", "env") if k not in d]
    out += [f"bad {k}={d[k]}" for k, v in ALLOWED.items() if k in d and d[k] not in v]
    return out

if __name__ == "__main__":
    print(problems("team=claims;product=triage;env=prod"))
    print(problems("team=Ops;env=prod"))
