"""
ask.py - ask one question from the command line.

    python ask.py "How many credits does Project Stage II carry?"
    python ask.py "..." --config B --show-passages
    python ask.py "..." --no-llm          (quote the best passage instead of using the model)
"""

import argparse
import textwrap

import rag


def main():
    p = argparse.ArgumentParser(description="Ask a question about the document.")
    p.add_argument("question", nargs="+", help="the question, in quotes")
    p.add_argument("--config", default="A", choices=sorted(rag.CONFIGS), help="chunk size config")
    p.add_argument("--model", default=rag.DEFAULT_MODEL, help="Ollama model name")
    p.add_argument("--no-llm", action="store_true", help="do not call the model, quote the passage")
    p.add_argument("--show-passages", action="store_true", help="print the retrieved passages")
    args = p.parse_args()

    question = " ".join(args.question)
    result = rag.answer(question, args.config, args.model, use_llm=not args.no_llm)

    print("\nQ:", question)
    print("\nA:", textwrap.fill(result["answer"], 100))
    print("\nPages used:", ", ".join(str(s["page"]) for s in result["sources"]) or "none")
    print("Mode:", result["mode"], "| time: %.2fs" % result["latency"],
          "| model RAM: %s GB" % result["memory_gb"])

    if args.show_passages:
        for s in result["sources"]:
            print("\n--- page %d (score %.2f) ---" % (s["page"], s["score"]))
            print(textwrap.fill(s["snippet"], 100))


if __name__ == "__main__":
    main()
