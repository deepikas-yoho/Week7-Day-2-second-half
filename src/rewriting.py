"""Offline query rewriting used for a deterministic, no-API-cost demonstration."""
import re

ABBREVIATIONS = {
    "wfh": "work from home",
    "pto": "paid time off",
    "hr": "human resources",
    "it": "information technology",
    "ot": "overtime",
}

def expand_abbreviations(query: str) -> str:
    words = query.split()
    return " ".join(ABBREVIATIONS.get(w.lower().strip("?!.,;:"), w) for w in words)

def rewrite_query(query: str) -> list[str]:
    expanded = expand_abbreviations(query).strip()
    clean = re.sub(r"[?!]+$", "", expanded).strip()
    if not clean:
        clean = query.strip()
    return [
        f"{clean} policy and guidelines",
        f"How does the company handle {clean}?",
        f"Requirements, eligibility and process for {clean}",
    ]

def rewrite_prompt(query: str) -> str:
    from .prompts import QUERY_REWRITE_PROMPT
    return QUERY_REWRITE_PROMPT.format(question=query)
