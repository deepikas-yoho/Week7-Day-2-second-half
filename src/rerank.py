from collections import defaultdict
from .config import RRF_K

def reciprocal_rank_fusion(rankings: list[list[str]], k: int = RRF_K) -> list[str]:
    """Fuse ranked ID lists using score = sum(1 / (k + rank))."""
    scores = defaultdict(float)
    first_seen = {}
    for result_list in rankings:
        for rank, doc_id in enumerate(result_list, start=1):
            scores[doc_id] += 1.0 / (k + rank)
            first_seen.setdefault(doc_id, len(first_seen))
    return sorted(scores, key=lambda doc_id: (-scores[doc_id], first_seen[doc_id]))
