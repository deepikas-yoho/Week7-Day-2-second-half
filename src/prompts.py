"""Prompt templates retained for an LLM-backed implementation."""
QUERY_REWRITE_PROMPT = """Rewrite the user's question into exactly 3 alternative search queries.
Expand abbreviations and preserve the original intent. Return only the 3 queries,
one per line. User question: {question}"""

HYDE_PROMPT = """Write a short, plausible hypothetical answer to the question below.
Do not refer to unavailable documents. Include likely terminology that would appear
in a useful source document. Keep it to 2-4 sentences.
Question: {question}"""
