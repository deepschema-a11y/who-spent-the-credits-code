"""split_shared.py - two ways to share a common cost."""
def proportional(direct, shared):
    total = sum(direct.values())
    return {k: round(v + shared * v / total, 2) for k, v in direct.items()}

def equal(direct, shared):
    return {k: round(v + shared / len(direct), 2) for k, v in direct.items()}

if __name__ == "__main__":
    direct = {"claims": 3000, "routing": 1500, "finance": 500}
    print(proportional(direct, 900))
    print(equal(direct, 900))
