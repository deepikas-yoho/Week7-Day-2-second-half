def hit_at_k(ranked_ids: list[str], relevant_ids: list[str], k: int = 3) -> float:
    return float(bool(set(ranked_ids[:k]) & set(relevant_ids)))

def evaluate_strategy(questions, search_fn, k: int = 3):
    hits = []
    for item in questions:
        ranked = search_fn(item["question"])
        hits.append(hit_at_k(ranked, item["relevant_ids"], k))
    return sum(hits) / len(hits) if hits else 0.0, hits
