"""eval_cost.py - calls and cost of one evaluation run."""
def run_cost(cases, candidates, judge=True, cost_per_call=0.004, judge_cost=0.012):
    answers = cases * candidates
    total = answers * cost_per_call + (answers * judge_cost if judge else 0)
    return answers * (2 if judge else 1), round(total, 2)

if __name__ == "__main__":
    print(run_cost(500, 5))
    print(run_cost(100, 3))
    print(run_cost(500, 5, judge=False))
