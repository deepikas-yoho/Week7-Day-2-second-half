from src.rewriting import expand_abbreviations, rewrite_query

def test_abbreviation_expansion():
    assert expand_abbreviations("wfh rules?") == "work from home rules?"

def test_three_rewrites():
    rewrites = rewrite_query("notice period")
    assert len(rewrites) == 3
    assert all(isinstance(q, str) and q for q in rewrites)
