"""loop_guard.py - stop an agent task at a step or cost ceiling."""
def run(step_costs, max_steps=8, max_usd=1.00):
    spent = 0.0
    for n, c in enumerate(step_costs, 1):
        if n > max_steps:
            return "stopped: steps", round(spent, 2)
        if spent + c > max_usd:
            return "stopped: cost", round(spent, 2)
        spent += c
    return "done", round(spent, 2)

if __name__ == "__main__":
    print(run([0.1, 0.12, 0.15]))
    print(run([0.3] * 10))
    print(run([0.01] * 20))
