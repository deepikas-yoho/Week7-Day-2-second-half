# Week 7 - Day 2: Advanced Retrieval II (Query Rewriting and HyDE)

This project implements the tasks from the supplied Week 7 Day 2 PDF:

- Query rewriting into three alternative phrasings, including abbreviation expansion.
- Retrieval for the original query and its rewrites, merged with Reciprocal Rank Fusion (RRF).
- Evaluation on 10 short/vague questions using Hit@3.
- HyDE: create a short hypothetical answer, vectorize it, and retrieve using that representation.
- Compare raw retrieval, query rewriting, HyDE, and the bonus combined strategy.
- Report latency and estimated cost.

## 1. Setup (Windows PowerShell)

```powershell
cd "C:\YOHO\TRAINING\Retrieval-Augmented Generation\week-7-day-2-secondhalf"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

If you already use the shared training environment, activate that environment instead.

## 2. Run the project

```powershell
python -m src.main
```

The program prints:
- Hit@3 for each retrieval strategy
- Average latency per query
- Estimated API cost (zero in offline mode)
- A question where HyDE helps and one where it hurts (when such examples exist)
- A short production-use recommendation

To save the comparison as CSV:

```powershell
python -m src.main --csv results.csv
```

## 3. Run tests

```powershell
pytest -q
```

## 4. Project structure

```text
week7-day2-secondhalf/
├── data/
│   └── documents.json
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── dataset.py
│   ├── evaluation.py
│   ├── hyde.py
│   ├── prompts.py
│   ├── rerank.py
│   ├── retrieval.py
│   ├── rewriting.py
│   └── main.py
├── tests/
│   ├── test_evaluation.py
│   ├── test_retrieval.py
│   └── test_rewriting.py
├── requirements.txt
└── README.md
```

## Notes about the measurements

This is a reproducible **offline teaching demo**. It uses TF-IDF vectors rather than a paid embedding API, and deterministic local rewriting / hypothetical-answer generation rather than an external LLM. Therefore the measured API cost is `$0.00`; local processing latency varies by computer. The values are measurements from your run, not hard-coded expected results. For production, replace the local generation functions and TF-IDF encoder with an LLM and embedding model, then record actual provider usage and cost.

The source PDF gives an illustrative expected output (`Hit@3 without rewrite: 0.60 | with rewrite: 0.80 | extra latency +0.9 s`), not a required fixed result.
