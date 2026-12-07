from src.retrieval import Retriever
from src.rerank import reciprocal_rank_fusion

def test_retriever_returns_matching_document():
    docs = [
        {"id": "a", "title": "Work from home", "text": "Remote work policy and approval."},
        {"id": "b", "title": "Salary", "text": "Monthly payroll date."},
    ]
    assert Retriever(docs).search("remote work", 1)[0] == "a"

def test_rrf_fuses_rankings():
    fused = reciprocal_rank_fusion([["a", "b"], ["b", "c"]])
    assert fused[0] in {"a", "b"}
    assert set(fused) == {"a", "b", "c"}
