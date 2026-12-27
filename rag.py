"""
rag.py - the whole assistant, in one plain file.

What happens, in order:
  1. read the PDF, one page at a time
  2. cut each page into small chunks and remember which page every chunk came from
  3. score every chunk against the question with BM25 (a classic keyword ranking formula)
  4. put the best chunks into a prompt and ask the local model (Ollama) to answer
  5. return the answer together with the pages it was built from

No internet, no API key, no cloud. The only network call is to Ollama on localhost.
"""

import json
import math
import os
import pickle
import re
import time
import urllib.error
import urllib.request
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
PDF_PATH = os.path.join(HERE, "data", "document.pdf")
INDEX_DIR = os.path.join(HERE, ".index")

DEFAULT_MODEL = "llama3.2:3b"
OLLAMA_URL = "http://localhost:11434"

# What the assistant says when the document does not contain the answer.
NOT_FOUND = "Not found in the document."

# Very common words carry no meaning for search, so we ignore them.
STOPWORDS = set("""a an the of and or in on at to for from by with is are was were be been being
this that these those it its as what which who whom whose when where how many much
does do did done i you he she we they me my your our their there here about into than then
if not no yes can could should would will shall may might must have has had also etc
list name give explain describe tell define""".split())

# Two configurations, so Part B can compare them. Only chunk size changes.
CONFIGS = {
    "A": {"chunk_size": 1200, "overlap": 200, "top_k": 6, "prefix": False,
          "label": "1200-character chunks"},
    "B": {"chunk_size": 600, "overlap": 100, "top_k": 6, "prefix": False,
          "label": "600-character chunks"},
    "C": {"chunk_size": 1200, "overlap": 200, "top_k": 6, "prefix": True,
          "label": "1200-character chunks, page heading added to every chunk"},
}

# Running headers and footers repeat on every page. They add noise, so we drop them.
JUNK = re.compile(r"(R22 B\.Tech\. AI & DS Syllabus|JNTU Hyderabad|Page \d+ of \d+)")

PROMPT_TEMPLATE = """You answer questions about a university syllabus document.

Rules:
1. Use only the passages below. Do not use outside knowledge.
2. After every fact, put the page number in brackets, like this: [page 12].
3. If the passages do not contain the answer, reply exactly: Not found in the document.
4. Keep the answer under 80 words.

Passages:
{passages}

Question: {question}
Answer:"""


# ---------------------------------------------------------------- reading the PDF

def read_pdf(path=PDF_PATH):
    """Return [(page_number, text), ...] for the whole document."""
    try:
        from pypdf import PdfReader
    except ImportError:
        raise SystemExit("pypdf is missing. Run: pip install -r requirements.txt")
    reader = PdfReader(path)
    pages = []
    for i, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        text = JUNK.sub(" ", text)
        # the PDF uses a symbol font for bullets, which comes out as private use
        # characters and shows as empty boxes. Drop them.
        text = re.sub(r"[\ue000-\uf8ff\ufffd]", " ", text)
        text = re.sub(r"[ \t]+", " ", text)
        text = re.sub(r"\n+", "\n", text).strip()
        if text:
            pages.append((i, text))
    return pages


def split_page(page_no, text, size, overlap):
    """Cut one page into overlapping chunks of about `size` characters.

    We cut between lines, never inside a line, so a table row like
    "AD402PC  Introduction to Artificial Intelligence" stays in one piece.
    """
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    chunks, buf, length = [], [], 0
    for line in lines:
        if buf and length + len(line) + 1 > size:
            chunks.append(" ".join(buf))
            # keep the last lines of the old chunk, up to `overlap` characters,
            # so an answer that straddles a boundary is still complete
            tail, tail_len = [], 0
            for old in reversed(buf):
                if tail_len + len(old) > overlap:
                    break
                tail.insert(0, old)
                tail_len += len(old) + 1
            buf, length = tail, tail_len
        buf.append(line)
        length += len(line) + 1
    if buf:
        chunks.append(" ".join(buf))
    return [{"page": page_no, "text": c} for c in chunks if len(c) > 60]


def page_heading(text):
    """The first line on a page that looks like a title, such as a course name."""
    for line in text.splitlines()[:8]:
        line = line.strip()
        if len(line) > 6 and (line.isupper() or ":" in line):
            return line[:90]
    return ""


def build_chunks(pages, cfg):
    """Turn pages into chunks, keeping the page number on every chunk.

    With cfg["prefix"] on, each chunk also carries the page heading, so a
    question that names a course can find that course's page more easily.
    """
    chunks = []
    for page_no, text in pages:
        heading = page_heading(text) if cfg["prefix"] else ""
        for chunk in split_page(page_no, text, cfg["chunk_size"], cfg["overlap"]):
            if heading:
                chunk["text"] = heading + " | " + chunk["text"]
            chunks.append(chunk)
    return chunks


# ---------------------------------------------------------------- searching

def tokenize(text):
    """Lowercase words, drop punctuation, stopwords and plural -s."""
    out = []
    for word in re.findall(r"[a-z0-9]+", text.lower()):
        if word in STOPWORDS or len(word) < 2:
            continue
        if len(word) > 3 and word.endswith("s"):
            word = word[:-1]
        out.append(word)
    return out


class Index:
    """A tiny BM25 index. BM25 ranks chunks by rare shared words, with length control."""

    def __init__(self, chunks):
        self.chunks = chunks
        self.terms = [tokenize(c["text"]) for c in chunks]
        self.tf = [Counter(t) for t in self.terms]
        self.N = len(chunks)
        self.avgdl = sum(len(t) for t in self.terms) / max(self.N, 1)
        df = Counter()
        for t in self.terms:
            for word in set(t):
                df[word] += 1
        self.idf = {w: math.log(1 + (self.N - n + 0.5) / (n + 0.5)) for w, n in df.items()}

    def score(self, query_terms, i, k1=1.5, b=0.75):
        tf = self.tf[i]
        length = len(self.terms[i]) or 1
        total = 0.0
        for word in query_terms:
            if word not in tf:
                continue
            freq = tf[word]
            total += self.idf.get(word, 0.0) * (freq * (k1 + 1)) / (
                freq + k1 * (1 - b + b * length / self.avgdl))
        return total

    def search(self, question, k=4):
        """Return [(score, chunk), ...] for the k best chunks."""
        query_terms = tokenize(question)
        if not query_terms:
            return []
        scored = [(self.score(query_terms, i), i) for i in range(self.N)]
        scored.sort(reverse=True)
        return [(s, self.chunks[i]) for s, i in scored[:k] if s > 0]


def get_index(cfg_name="A", rebuild=False):
    """Load the index from disk, or build it once and save it."""
    cfg = CONFIGS[cfg_name]
    os.makedirs(INDEX_DIR, exist_ok=True)
    cache = os.path.join(INDEX_DIR, "index_%s_%s.pkl" % (cfg_name, cfg["chunk_size"]))
    if os.path.exists(cache) and not rebuild:
        with open(cache, "rb") as f:
            return pickle.load(f)
    pages = read_pdf()
    index = Index(build_chunks(pages, cfg))
    with open(cache, "wb") as f:
        pickle.dump(index, f)
    return index


# ---------------------------------------------------------------- the model

def ollama_running():
    try:
        with urllib.request.urlopen(OLLAMA_URL + "/api/tags", timeout=2) as r:
            return r.status == 200
    except Exception:
        return False


def call_ollama(prompt, model=DEFAULT_MODEL, timeout=300):
    """Send one prompt to the local model and return Ollama's full JSON reply."""
    body = json.dumps({
        "model": model,
        "prompt": prompt,
        "stream": False,
        "options": {"temperature": 0, "num_ctx": 4096},
    }).encode("utf-8")
    request = urllib.request.Request(OLLAMA_URL + "/api/generate", data=body,
                                     headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as r:
            return json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        raise SystemExit("Ollama answered with an error: %s. Is the model pulled? "
                         "Run: ollama pull %s" % (e.read().decode("utf-8", "ignore")[:200], model))


def model_memory_gb():
    """How much RAM the loaded model is using, as reported by Ollama."""
    try:
        with urllib.request.urlopen(OLLAMA_URL + "/api/ps", timeout=5) as r:
            data = json.loads(r.read().decode("utf-8"))
        total = sum(m.get("size", 0) for m in data.get("models", []))
        return round(total / 1024 ** 3, 2)
    except Exception:
        return None


def build_prompt(question, hits):
    passages = "\n\n".join("[page %d] %s" % (c["page"], c["text"]) for _, c in hits)
    return PROMPT_TEMPLATE.format(passages=passages, question=question)


def extractive_answer(hits):
    """No model available: quote the best matching passage.

    This is the fallback for demos when Ollama is not running, not an evaluation mode.
    """
    score, chunk = hits[0]
    text = chunk["text"]
    if len(text) > 400:
        text = text[:400].rsplit(" ", 1)[0] + " ..."
    return text + " [page %d]" % chunk["page"]


# ---------------------------------------------------------------- the public call

def answer(question, cfg_name="A", model=DEFAULT_MODEL, use_llm=True, index=None):
    """Answer one question. Returns a dict with the answer, sources, timing and mode."""
    cfg = CONFIGS[cfg_name]
    if index is None:
        index = get_index(cfg_name)
    started = time.time()
    hits = index.search(question, cfg["top_k"])
    sources = [{"page": c["page"], "score": round(s, 2), "snippet": c["text"][:300]}
               for s, c in hits]

    if not hits:
        # Not one word in the question appears in the document. Do not guess.
        return {"question": question, "answer": NOT_FOUND, "sources": [],
                "mode": "refused (no match)", "model": model,
                "latency": round(time.time() - started, 2), "memory_gb": model_memory_gb()}

    if use_llm and ollama_running():
        raw = call_ollama(build_prompt(question, hits), model)
        text = (raw.get("response") or "").strip()
        mode = "ollama:" + model
        tokens = raw.get("eval_count")
    else:
        text = extractive_answer(hits)
        mode = "extractive (no model)"
        tokens = None

    return {"question": question, "answer": text, "sources": sources, "mode": mode,
            "model": model if use_llm else "none",
            "latency": round(time.time() - started, 2), "tokens": tokens,
            "memory_gb": model_memory_gb()}


if __name__ == "__main__":
    idx = get_index("A")
    print("chunks:", len(idx.chunks), "pages:", len({c["page"] for c in idx.chunks}))
    print(json.dumps(answer("How many credits does Project Stage II carry?", use_llm=False),
                     indent=2)[:800])
