"""split.py - divide a shared cost by use, keeping a floor for each user."""
def split(cost, usage, floor_share=0.1):
    teams = len(usage)
    fixed = cost * floor_share
    total = sum(usage.values())
    return {t: round(fixed / teams + (cost - fixed) * u / total, 2)
            for t, u in usage.items()}

if __name__ == "__main__":
    print(split(882, {"claims": 6000, "routing": 2500, "support": 1400, "finance": 100}))
