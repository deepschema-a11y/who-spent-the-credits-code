"""strip_quotes.py - remove quoted history from an email body."""
import re

def strip(body):
    keep = []
    for line in body.splitlines():
        if re.match(r"\s*(On .+ wrote:|-----Original Message-----)", line):
            break
        if not line.lstrip().startswith(">"):
            keep.append(line)
    return "\n".join(keep).strip()

if __name__ == "__main__":
    mail = "Still no refund.\n\nOn Tue, Ana wrote:\n> We are looking into it."
    print(strip(mail))
