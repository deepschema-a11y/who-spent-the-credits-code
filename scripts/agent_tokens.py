"""agent_tokens.py - input tokens of a task as steps accumulate."""
def total_input(steps, fixed=3000, per_step_result=800):
    return sum(fixed + per_step_result * n for n in range(steps))

if __name__ == "__main__":
    for s in (3, 10, 30):
        print(s, total_input(s))
