"""cache_key.py - a cache key that changes when the data does."""
import hashlib

def key(question, data_version, model):
    norm = " ".join(question.lower().split())
    return hashlib.sha256(f"{model}|{data_version}|{norm}".encode()).hexdigest()[:12]

if __name__ == "__main__":
    print(key("Where is my parcel?", "v7", "small") == key("where  is my parcel?", "v7", "small"))
    print(key("Where is my parcel?", "v7", "small") == key("Where is my parcel?", "v8", "small"))
