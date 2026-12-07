import argparse
import csv
import time
from pathlib import Path

from .dataset import load_documents, load_questions
from .evaluation import hit_at_k
from .hyde import generate_hypothetical_answer
from .rerank import reciprocal_rank_fusion
from .retrieval import Retriever
from .rewriting import rewrite_query

def run():
    parser = argparse.ArgumentParser(description="Week 7 Day 2 retrieval strategy comparison")
    parser.add_argument("--csv", help="Optional path to save comparison CSV")
    args = parser.parse_args()

    docs = load_documents()
    questions = load_questions()
    retriever = Retriever(docs)

    strategies = {
        "Raw question": lambda q: retriever.search(q, 3),
        "Query rewriting + RRF": lambda q: reciprocal_rank_fusion(
            [retriever.search(q, 3)] + [retriever.search(r, 3) for r in rewrite_query(q)]
        )[:3],
        "HyDE": lambda q: retriever.search(generate_hypothetical_answer(q), 3),
        "Rewriting + HyDE + RRF": lambda q: reciprocal_rank_fusion(
            [retriever.search(q, 3)]
            + [retriever.search(r, 3) for r in rewrite_query(q)]
            + [retriever.search(generate_hypothetical_answer(q), 3)]
        )[:3],
    }

    results = {}
    per_question = {}
    for name, search_fn in strategies.items():
        hits = []
        elapsed = 0.0
        for item in questions:
            start = time.perf_counter()
            ranked = search_fn(item["question"])
            elapsed += time.perf_counter() - start
            hits.append(hit_at_k(ranked, item["relevant_ids"], 3))
            per_question.setdefault(item["question"], {})[name] = ranked
        results[name] = {
            "hit": sum(hits) / len(hits),
            "latency": elapsed / len(questions),
            "cost": 0.0,  # all generation and vectorization are local
        }

    print("\\nWEEK 7 - DAY 2: RETRIEVAL STRATEGY EVALUATION")
    print("-" * 78)
    print(f"{'Strategy':30} {'Hit@3':>9} {'Latency/query':>17} {'Cost':>12}")
    print("-" * 78)
    for name, row in results.items():
        print(f"{name:30} {row['hit']:>8.2f} {row['latency']*1000:>14.2f} ms ${row['cost']:>10.4f}")
    print("\\nHyDE examples (compared with raw question):")
    helped = hurt = None
    for item in questions:
        q = item["question"]
        raw_hit = hit_at_k(per_question[q]["Raw question"], item["relevant_ids"])
        hyde_hit = hit_at_k(per_question[q]["HyDE"], item["relevant_ids"])
        if hyde_hit > raw_hit and helped is None:
            helped = q
        if hyde_hit < raw_hit and hurt is None:
            hurt = q
    print(f"  Helped: {helped or 'No helping example in this small demo dataset.'}")
    print(f"  Hurt:   {hurt or 'No hurting example in this small demo dataset.'}")

    print("\\nProduction guidance:")
    print("  - Query rewriting: use for short, vague, abbreviated or multi-intent questions.")
    print("  - HyDE: use when a question is difficult to match lexically; validate because")
    print("    generated hypothetical details can introduce retrieval drift.")
    print("  - Combined RRF: use when recall is important and added retrieval latency is acceptable.")

    if args.csv:
        out = Path(args.csv)
        with out.open("w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["Strategy", "Hit@3", "Average latency (ms)", "Estimated cost (USD)"])
            for name, row in results.items():
                writer.writerow([name, f"{row['hit']:.2f}", f"{row['latency']*1000:.3f}", f"{row['cost']:.4f}"])
        print(f"\\nSaved: {out.resolve()}")

if __name__ == "__main__":
    run()
