"""crossover.py - busy share at which reserved capacity becomes cheaper."""
def crossover(hourly_capacity, tokens_per_hour_at_full, per_million):
    full_value = tokens_per_hour_at_full / 1e6 * per_million
    share = hourly_capacity / full_value
    return round(share, 2) if share <= 1 else None

if __name__ == "__main__":
    print(crossover(20.0, 12_000_000, 3.0))
    print(crossover(50.0, 12_000_000, 3.0))
