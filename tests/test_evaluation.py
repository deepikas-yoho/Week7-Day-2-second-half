from src.evaluation import hit_at_k

def test_hit_at_three():
    assert hit_at_k(["x", "b", "c", "a"], ["a"], 3) == 0.0
    assert hit_at_k(["x", "b", "a"], ["a"], 3) == 1.0
