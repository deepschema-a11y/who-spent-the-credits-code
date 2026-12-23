"""cascade.py - blended cost and accuracy of a two-stage setup."""
def cascade(cheap_cost, dear_cost, escalate, cheap_acc_kept, dear_acc):
    cost = cheap_cost + escalate * dear_cost
    acc = (1 - escalate) * cheap_acc_kept + escalate * dear_acc
    return round(cost, 3), round(acc, 3)

if __name__ == "__main__":
    print(cascade(0.40, 7.50, 0.10, 0.95, 0.93))
