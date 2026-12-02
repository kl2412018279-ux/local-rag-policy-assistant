"""Evaluate the RAG assistant: accuracy, retrieval, language and refusals."""
import json
import os
import re
import time
from datetime import datetime

from rag_core import ask, count, CHAT_MODEL, EMBED_MODEL

TEST_FILE = os.path.join("eval", "test_questions.json")
REPORT_FILE = os.path.join("eval", "results.md")

REFUSAL_PHRASES = [
    "couldn't find", "could not find", "not in the documents", "not mentioned",
    "tidak dapat", "tidak jumpa", "tiada maklumat",
]

MALAY_WORDS = {
    "yang", "dan", "untuk", "adalah", "tidak", "dengan", "perlu", "hari", "boleh", "anda",
    "ini", "dalam", "akan", "kepada", "sebelum", "setiap", "bagi", "jam", "bulan", "tahun",
    "staf", "pelawat", "penyewa", "sebanyak", "selama", "harus", "diproses", "mendapat",
    "cuti", "tahunan", "kata", "laluan", "ditukar", "pembelian", "diluluskan", "oleh",
}
ENGLISH_WORDS = {
    "the", "and", "is", "are", "for", "to", "of", "must", "be", "within", "days", "you",
    "with", "before", "every", "staff", "get", "per", "year", "hours", "months", "visitors",
    "required", "needed", "leave", "annual", "should", "by", "a", "an",
}


def is_refusal(answer: str) -> bool:
    a = answer.lower()
    return any(p in a for p in REFUSAL_PHRASES)


def has_keywords(answer: str, keywords, match: str = "any") -> bool:
    a = answer.lower()
    hits = [k.lower() in a for k in keywords]
    return all(hits) if match == "all" else any(hits)


def detect_lang(text: str) -> str:
    """Rough language guess: 'en', 'ms', 'mixed' or 'unknown'."""
    words = re.findall(r"[a-zA-Z]+", text.lower())
    ms = sum(w in MALAY_WORDS for w in words)
    en = sum(w in ENGLISH_WORDS for w in words)
    if ms >= 2 and en >= 2:
        return "mixed"
    if ms == en:
        return "unknown"
    return "ms" if ms > en else "en"


def pct(n, d):
    return f"{100 * n / d:.0f}%" if d else "n/a"


def clean(text: str, limit: int = 110) -> str:
    text = text.replace("|", "/").replace("\n", " ").strip()
    return text[:limit] + ("..." if len(text) > limit else "")


def tick(value):
    return "-" if value is None else ("✅" if value else "❌")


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
            correct_ok = has_keywords(answer, t["keywords"], t.get("match", "any")) and not is_refusal(answer)
            detected = detect_lang(answer)
            lang_ok = detected == t["lang"] or detected == "unknown"
            passed = correct_ok and lang_ok
        else:
            retrieval_ok, correct_ok, lang_ok, detected = None, None, None, "-"
            passed = is_refusal(answer)

        rows.append({**t, "answer": answer, "sources": sources, "retrieval_ok": retrieval_ok,
                     "correct_ok": correct_ok, "lang_ok": lang_ok, "detected": detected,
                     "passed": passed, "latency": latency})
        print(f"[{i}/{len(tests)}] {'PASS' if passed else 'FAIL'}  {t['question']}  ({latency:.1f}s)")

    ins = [r for r in rows if r["should_answer"]]
    outs = [r for r in rows if not r["should_answer"]]
    metrics = {
        "Retrieval hit rate": pct(sum(r["retrieval_ok"] for r in ins), len(ins)),
        "Answer correctness": pct(sum(r["correct_ok"] for r in ins), len(ins)),
        "Language match": pct(sum(r["lang_ok"] for r in ins), len(ins)),
        "Overall pass (in-scope)": pct(sum(r["passed"] for r in ins), len(ins)),
        "Refusal accuracy (out-of-scope)": pct(sum(r["passed"] for r in outs), len(outs)),
        "Average latency": f"{sum(r['latency'] for r in rows) / len(rows):.1f}s",
    }

    print("\n========== RESULTS ==========")
    for name, value in metrics.items():
        print(f"{name:32}: {value}")

    lines = [
        "# Evaluation Results",
        "",
        f"- **Date:** {datetime.now():%Y-%m-%d %H:%M}",
        f"- **Models:** {CHAT_MODEL} (chat), {EMBED_MODEL} (embeddings)",
        f"- **Test questions:** {len(ins)} in-scope, {len(outs)} out-of-scope",
        "",
        "| Metric | Score |",
        "|---|---|",
    ]
    lines += [f"| {k} | {v} |" for k, v in metrics.items()]
    lines += [
        "",
        "## Details",
        "",
        "| # | Lang | Question | Pass | Correct | Language | Retrieved | Answer |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for i, r in enumerate(rows, 1):
        lang_cell = "-" if r["lang_ok"] is None else f"{tick(r['lang_ok'])} {r['detected']}"
        lines.append(
            f"| {i} | {r['lang']} | {clean(r['question'], 70)} | {tick(r['passed'])} | "
            f"{tick(r['correct_ok'])} | {lang_cell} | {tick(r['retrieval_ok'])} | {clean(r['answer'])} |"
        )

    with open(REPORT_FILE, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print(f"\nReport saved to {REPORT_FILE}")


if __name__ == "__main__":
    main()