"""cost_lint.py - flag risky patterns in SQL files."""
import re

RULES = [
    ("model call in a view", r"create\s+(or\s+replace\s+)?view[\s\S]*\bai_\w+\s*\("),
    ("model call with no where or limit", r"^(?![\s\S]*\b(where|limit)\b)[\s\S]*\bai_complete\s*\("),
    ("warehouse never suspends", r"auto_suspend\s*=\s*0\b"),
]

def lint(sql):
    return [name for name, pat in RULES if re.search(pat, sql, re.I)]

if __name__ == "__main__":
    print(lint("create or replace view v as select ai_sentiment(body) from t"))
    print(lint("select ai_complete('m', body) from t"))
    print(lint("select ai_complete('m', body) from t where d = current_date"))
