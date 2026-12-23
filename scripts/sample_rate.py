"""sample_rate.py - monthly cost of judging a share of traffic."""
def judged(requests_per_day, rate, judge_cost=0.012, days=30):
    return round(requests_per_day * rate * judge_cost * days)

if __name__ == "__main__":
    for rate in (1.0, 0.1, 0.02):
        print(rate, judged(5000, rate))
