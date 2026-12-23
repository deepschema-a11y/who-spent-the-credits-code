"""agent_guard.py - stop an agent loop by steps or spend."""
def run(step_costs, max_steps=8, max_usd=0.50):
    spent = 0.0
    for n, cost in enumerate(step_costs, 1):
        if n > max_steps:
            return n - 1, round(spent, 2), "step limit"
        if spent + cost > max_usd:
            return n - 1, round(spent, 2), "spend limit"
        spent += cost
    return len(step_costs), round(spent, 2), "finished"

if __name__ == "__main__":
    growing = [0.02 * i for i in range(1, 30)]
    print(run(growing))
    print(run([0.02, 0.03]))
