"""guard_rows.py - refuse large model runs outside production."""
def allow(env, rows, limit=2000):
    if env == "prod" or rows <= limit:
        return True, "ok"
    return False, f"{rows:,} rows in {env}; sample or request an exception"

if __name__ == "__main__":
    print(allow("dev", 500))
    print(allow("dev", 250_000))
    print(allow("prod", 250_000))
