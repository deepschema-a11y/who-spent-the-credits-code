"""quiz_estimate.py - compare a person's guess with the calculation."""
def judge(guess, actual):
    ratio = max(guess, actual) / max(min(guess, actual), 0.01)
    return "close" if ratio <= 2 else ("off by " + str(round(ratio)) + " times")

if __name__ == "__main__":
    print(judge(20, 31))
    print(judge(5, 190))
