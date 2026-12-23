"""wasted.py - money spent on a service since its last use."""
def wasted(monthly, months_unused):
    return monthly * months_unused

if __name__ == "__main__":
    print(wasted(310, 7) + wasted(1900, 7))
