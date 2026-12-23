"""prefilter.py - drop text that does not need a model."""
import re

AUTO = re.compile(r"^(out of office|automatic reply|delivery status)", re.I)

def clean(text):
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.split(r"\n--\s*\n|\nThis email and any attachments", text)[0]
    return " ".join(text.split())

def useful(rows):
    seen, out = set(), []
    for r in rows:
        t = clean(r)
        if len(t) < 3 or AUTO.match(t) or t.lower() in seen:
            continue
        seen.add(t.lower())
        out.append(t)
    return out

if __name__ == "__main__":
    data = ["<p>Parcel arrived crushed</p>", "parcel arrived   crushed",
            "Out of office until Monday", "", "Where is my refund?\n-- \nAna"]
    print(useful(data))
