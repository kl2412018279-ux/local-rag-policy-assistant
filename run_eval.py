"""Evaluate the RAG assistant against a fixed set of test questions."""
import json
import os
import time
from datetime import datetime

from rag_core import ask, count, CHAT_MODEL, EMBED_MODEL

TEST_FILE = os.path.join("eval", "test_questions.json")
REPORT_FILE = os.path.join("eval", "results.md")

REFUSAL_PHRASES = [
    "couldn't find", "could not find", "not in the documents", "not mentioned",
    "tidak dapat", "tidak jumpa", "tiada maklumat",
]


def is_refusal(answer: str) -> bool:
    a = answer.lower()
    return any(p in a for p in REFUSAL_PHRASES)


def has_keyword(answer: str, keywords) -> bool:
    a = answer.lower()
    return any(k.lower() in a for k in keywords)


def pct(n, d):
    return f"{100 * n / d:.0f}%" if d else "n/a"


def clean(text: str, limit: int = 120) -> str:
    text = text.replace("|", "/").replace("\n", " ").strip()
    return text[:limit] + ("..." if len(text) > limit else "")


def main():
    if count() == 0:
        print("No documents in the database. Run: python ingest.py")
        return

    with open(TEST_FILE, "r", encoding="utf-8") as f:
        tests = json.load(f)

    rows = []
    for i, t in enumerate(tests, 1):
        start = time.time()
        result = ask(t["question"])
        latency = time.time() - start
        answer, sources = result["answer"], result["sources"]

        if t["should_answer"]:
            retrieval_ok = t["expected_source"] in sources
            answer_ok = has_keyword(answer, t["keywords"]) and not is_refusal(answer)
        else:
            retrieval_ok = None
            answer_ok = is_refusal(answer)

        rows.append({**t, "answer": answer, "sources": sources,
                     "retrieval_ok": retrieval_ok, "answer_ok": answer_ok, "latency": latency})
        print(f"[{i}/{len(tests)}] {'PASS' if answer_ok else 'FAIL'}  {t['question']}  ({latency:.1f}s)")

    in_scope = [r for r in rows if r["should_answer"]]
    out_scope = [r for r in rows if not r["should_answer"]]
    retrieval = pct(sum(r["retrieval_ok"] for r in in_scope), len(in_scope))
    accuracy = pct(sum(r["answer_ok"] for r in in_scope), len(in_scope))
    refusal = pct(sum(r["answer_ok"] for r in out_scope), len(out_scope))
    avg_latency = sum(r["latency"] for r in rows) / len(rows)

    print("\n========== RESULTS ==========")
    print(f"Retrieval hit rate : {retrieval}")
    print(f"Answer accuracy    : {accuracy}")
    print(f"Refusal accuracy   : {refusal}")
    print(f"Average latency    : {avg_latency:.1f}s")

    lines = [
        "# Evaluation Results",
        "",
        f"- **Date:** {datetime.now():%Y-%m-%d %H:%M}",
        f"- **Models:** {CHAT_MODEL} (chat), {EMBED_MODEL} (embeddings)",
        f"- **Test questions:** {len(in_scope)} in-scope, {len(out_scope)} out-of-scope",
        "",
        "| Metric | Score |",
        "|---|---|",
        f"| Retrieval hit rate | {retrieval} |",
        f"| Answer accuracy | {accuracy} |",
        f"| Refusal accuracy (out-of-scope) | {refusal} |",
        f"| Average latency | {avg_latency:.1f}s |",
        "",
        "## Details",
        "",
        "| # | Question | Pass | Retrieved | Answer |",
        "|---|---|---|---|---|",
    ]
    for i, r in enumerate(rows, 1):
        retrieved = "-" if r["retrieval_ok"] is None else ("✅" if r["retrieval_ok"] else "❌")
        lines.append(f"| {i} | {clean(r['question'], 80)} | {'✅' if r['answer_ok'] else '❌'} | {retrieved} | {clean(r['answer'])} |")

    with open(REPORT_FILE, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print(f"\nReport saved to {REPORT_FILE}")


if __name__ == "__main__":
    main()