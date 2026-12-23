"""trim.py - remove quoted email history and signatures."""
import re

def trim(text, limit=2000):
    text = re.split(r"\n(?:On .+ wrote:|-{2,}\s*$|From: )", text, flags=re.M)[0]
    text = "\n".join(l for l in text.splitlines() if not l.startswith(">"))
    return re.sub(r"\n{3,}", "\n\n", text).strip()[:limit]

if __name__ == "__main__":
    mail = "Parcel arrived crushed.\n\n\n\nOn Tuesday Ana wrote:\n> where is it\n"
    print(repr(trim(mail)))
