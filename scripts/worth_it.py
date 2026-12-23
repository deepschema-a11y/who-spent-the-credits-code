"""worth_it.py - months to repay the effort of a saving."""
def payback(effort_days, saving_per_month, day_cost=600):
    return round(effort_days * day_cost / saving_per_month, 1)

if __name__ == "__main__":
    print(payback(10, 40))
    print(payback(2, 900))
