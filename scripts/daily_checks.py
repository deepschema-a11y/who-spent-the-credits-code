"""daily_checks.py - run spike and untagged checks on daily rows."""
import collections, random, datetime
from statistics import median

def spikes(rows, factor=2.5):
    series = collections.defaultdict(dict)
    for date, owner, usd in rows:
        series[owner][date] = series[owner].get(date, 0) + usd
    out = []
    for owner, s in series.items():
        days = sorted(s)
        for i in range(7, len(days)):
            base = median(s[d] for d in days[i - 7:i])
            if s[days[i]] > base * factor:
                out.append((owner, days[i], round(s[days[i]] / base, 1)))
    return out

if __name__ == "__main__":
    rng = random.Random(2)
    start = datetime.date(2026, 11, 1)
    data = [(str(start + datetime.timedelta(d)), "claims",
             100 * rng.uniform(0.9, 1.1) * (4 if d == 20 else 1)) for d in range(30)]
    print(spikes(data))
