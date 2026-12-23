"""switch.py - monthly saving and the errors it adds."""
def switch(items, old_cost, new_cost, old_acc, new_acc):
    saving = (old_cost - new_cost) * items / 1000
    extra_errors = round((old_acc - new_acc) * items)
    return {"saving": round(saving), "extra_errors": extra_errors}

if __name__ == "__main__":
    print(switch(90_000, 7.5, 0.4, 0.95, 0.94))
