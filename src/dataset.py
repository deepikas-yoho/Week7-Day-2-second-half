import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "documents.json"

def load_documents():
    with DATA_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)

def load_questions():
    docs = load_documents()
    return [
        {"question": "wfh rules?", "relevant_ids": ["d01", "d02"]},
        {"question": "notice period", "relevant_ids": ["d03"]},
        {"question": "how many leaves?", "relevant_ids": ["d04"]},
        {"question": "medical leave process", "relevant_ids": ["d05"]},
        {"question": "WFH equipment?", "relevant_ids": ["d06"]},
        {"question": "salary date", "relevant_ids": ["d07"]},
        {"question": "late coming policy", "relevant_ids": ["d08"]},
        {"question": "probation duration", "relevant_ids": ["d09"]},
        {"question": "maternity leave", "relevant_ids": ["d10"]},
        {"question": "expense claim deadline", "relevant_ids": ["d11"]},
    ]
