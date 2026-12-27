"""
measure.py - run the 25 test questions and write the score sheet.

    python measure.py              run both chunk-size configs
    python measure.py --config A   run one config
    python measure.py --no-llm     retrieval baseline, no model at all

Writes evaluation/results_<config>_<mode>.md and .csv, and evaluation/before_after.md
when both configs have been run.
"""

import argparse
import csv
import os
import statistics
import sys
import time

import rag

HERE = os.path.dirname(os.path.abspath(__file__))
QUESTIONS = os.path.join(HERE, "data", "eval_questions.csv")
OUT = os.path.join(HERE, "evaluation")


def load_questions():
    with open(QUESTIONS, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def grade(row, answer_text):
    """Correct / wrong / hallucinated, using the accept list written in the CSV."""
    text = answer_text.lower()
    if row["type"] == "unanswerable":
        refused = ("not found" in text or "not in the document" in text
                   or "no information" in text or "does not contain" in text)
        return "correct (refused)" if refused else "HALLUCINATED"
    accept = [a for a in row["accept"].split("|") if a]
    if not accept:
        return "unscored"
    return "correct" if any(a in text for a in accept) else "wrong"


def run_config(cfg_name, use_llm, retrieval_only=False):
    cfg = rag.CONFIGS[cfg_name]
    questions = load_questions()
    print("Building index for config %s (%s) ..." % (cfg_name, cfg["label"]))
    index = rag.get_index(cfg_name, rebuild=True)
    print("  %d chunks from %d pages" % (len(index.chunks), len({c["page"] for c in index.chunks})))

    rows = []
    for row in questions:
        if retrieval_only:
            hits = index.search(row["question"], cfg["top_k"])
            result = {"answer": "", "sources": [{"page": c["page"]} for _, c in hits],
                      "latency": 0.0, "memory_gb": None, "mode": "retrieval only"}
        else:
            result = rag.answer(row["question"], cfg_name, use_llm=use_llm, index=index)
        cited = [s["page"] for s in result["sources"]]
        hit = "yes" if row["source_page"] and int(row["source_page"]) in cited else "no"
        if row["type"] == "unanswerable":
            hit = "n/a"
        rows.append({
            "id": row["id"], "type": row["type"], "question": row["question"],
            "gold_answer": row["gold_answer"], "source_page": row["source_page"],
            "answer": result["answer"].replace("\n", " "),
            "cited_pages": ",".join(str(p) for p in cited),
            "retrieval_hit": hit,
            "result": ("n/a" if (retrieval_only and row["type"] == "unanswerable")
                       else ("hit" if hit == "yes" else ("miss" if hit == "no" else "n/a"))
                       if retrieval_only else
                       ("n/a (no model)" if (not use_llm and row["type"] == "unanswerable")
                        else grade(row, result["answer"]))),
            "latency_s": result["latency"],
            "memory_gb": result["memory_gb"],
            "mode": result["mode"],
        })
        print("  %-4s %-13s %5.2fs  %s" % (row["id"], rows[-1]["result"], result["latency"],
                                           result["answer"][:60].replace("\n", " ")))
    return rows


def summarise(rows, cfg_name, use_llm, retrieval_only=False):
    answerable = [r for r in rows if r["type"] != "unanswerable"]
    unanswerable = [r for r in rows if r["type"] == "unanswerable"]
    right = sum(1 for r in answerable if r["result"] in ("correct", "hit"))
    refused = sum(1 for r in unanswerable if r["result"].startswith("correct"))
    halluc = sum(1 for r in unanswerable if r["result"] == "HALLUCINATED")
    lat = [r["latency_s"] for r in rows]
    mem = [r["memory_gb"] for r in rows if r["memory_gb"]]
    hits = sum(1 for r in answerable if r["retrieval_hit"] == "yes")
    n = max(len(answerable), 1)
    return {
        "config": cfg_name,
        "chunks": rag.CONFIGS[cfg_name]["label"],
        "mode": ("retrieval only (no model)" if retrieval_only
                 else ("ollama" if use_llm else "extractive (no model)")),
        "n_chunks": len(rows),
        "answer_accuracy": ("%d/%d = %.0f%%" % (right, n, 100.0 * right / n)) if not retrieval_only else "not measured",
        "answer_accuracy_pct": (100.0 * right / n) if not retrieval_only else None,
        "retrieval_hit": "%d/%d = %.0f%%" % (hits, n, 100.0 * hits / n),
        "hit_pct": 100.0 * hits / n,
        "refusals": ("%d/%d" % (refused, len(unanswerable))) if use_llm and not retrieval_only else "not measured",
        "hallucinations": ("%d/%d" % (halluc, len(unanswerable))) if use_llm and not retrieval_only else "not measured",
        "avg_latency": ("%.2f s" % statistics.mean(lat)) if not retrieval_only else "not measured",
        "p50_latency": ("%.2f s" % statistics.median(lat)) if not retrieval_only else "not measured",
        "max_latency": ("%.2f s" % max(lat)) if not retrieval_only else "not measured",
        "memory": ("%.2f GB" % max(mem)) if mem else "not measured",
    }


def write_outputs(rows, summary):
    os.makedirs(OUT, exist_ok=True)
    retrieval_only = summary["mode"].startswith("retrieval")
    tag = "%s_%s" % (summary["config"],
                     "llm" if summary["mode"] == "ollama"
                     else ("retrieval" if retrieval_only else "nomodel"))
    csv_path = os.path.join(OUT, "results_%s.csv" % tag)
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    md = ["# Evaluation results - config %s (%s)" % (summary["config"], summary["chunks"]),
          "", "Mode: %s" % summary["mode"], "",
          "| Metric | Value |", "|---|---|",
          "| Retrieval accuracy: gold page inside the retrieved passages | %s |" % summary["retrieval_hit"],
          "| Answer accuracy on the 20 answerable questions | %s |" % summary["answer_accuracy"],
          "| Unanswerable questions refused | %s |" % summary["refusals"],
          "| Unanswerable questions invented | %s |" % summary["hallucinations"],
          "| Average response time | %s |" % summary["avg_latency"],
          "| Median response time | %s |" % summary["p50_latency"],
          "| Slowest response | %s |" % summary["max_latency"],
          "| Model memory, peak seen (Ollama) | %s |" % summary["memory"],
          "", "| # | Type | Question | Gold answer | Cited pages | Retrieval hit | Score | Time | Model answer |",
          "|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        md.append("| %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (
            r["id"], r["type"], r["question"], r["gold_answer"] or "-", r["cited_pages"] or "-",
            r["retrieval_hit"], r["result"],
            ("%.2fs" % r["latency_s"]) if not retrieval_only else "-",
            (r["answer"][:220].replace("|", "/") if r["answer"] else "-")))
    path = os.path.join(OUT, "results_%s.md" % tag)
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(md) + "\n")
    print("Wrote %s\nWrote %s" % (csv_path, path))
    return summary


def write_before_after(summaries):
    path = os.path.join(OUT, "before_after.md")
    names = [n for n in ("A", "B", "C") if n in summaries]
    keys = [("retrieval_hit", "Retrieval accuracy, 20 answerable questions"),
            ("answer_accuracy", "Answer accuracy, 20 answerable questions"),
            ("refusals", "Unanswerable questions refused"),
            ("hallucinations", "Unanswerable questions invented"),
            ("avg_latency", "Average response time"),
            ("p50_latency", "Median response time"),
            ("memory", "Model memory")]
    rows = ["# Before and after", "",
            "Same 25 questions, same retrieval formula (BM25), same prompt and same model in every",
            "column that has one. Only one thing changes between A and B: the chunk size.",
            "C is an extra experiment: same as A but with the page heading copied into every chunk.", "",
            "| Metric | " + " | ".join("%s: %s" % (n, summaries[n]["chunks"]) for n in names) + " |",
            "|" + "---|" * (len(names) + 1)]
    for key, label in keys:
        rows.append("| %s | " % label + " | ".join(summaries[n][key] for n in names) + " |")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(rows) + "\n")
    print("Wrote", path)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--config", choices=["A", "B", "C", "both", "all"], default="all")
    p.add_argument("--no-llm", action="store_true", help="quote the passage instead of asking the model")
    p.add_argument("--retrieval-only", action="store_true",
                   help="do not answer at all: only check whether the gold page was retrieved")
    args = p.parse_args()
    use_llm = not args.no_llm
    if use_llm and not args.retrieval_only and not rag.ollama_running():
        print("Ollama is not running on %s, so the model cannot be used." % rag.OLLAMA_URL)
        print("Start Ollama, or run: python measure.py --retrieval-only")
        sys.exit(1)

    if args.config == "all":
        names = ["A", "B", "C"]
    elif args.config == "both":
        names = ["A", "B"]
    else:
        names = [args.config]

    summaries = {}
    for name in names:
        rows = run_config(name, use_llm, args.retrieval_only)
        summaries[name] = write_outputs(rows, summarise(rows, name, use_llm, args.retrieval_only))
        print()
    if len(summaries) > 1:
        write_before_after(summaries)


if __name__ == "__main__":
    main()
