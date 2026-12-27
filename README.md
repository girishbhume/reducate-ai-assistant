# On-device syllabus assistant

A question answering assistant that runs fully on one laptop. It reads a 145 page public
syllabus document, finds the passages that answer your question, and answers using a small
open model running locally through Ollama. Every answer shows the page it came from, and
when the answer is not in the document it says so instead of guessing.

Built for Assignment 1 (AI and Data Science Intern), Reducate.ai, December 2026.

Girish Bhume, Pune.

---

## The document

Jawaharlal Nehru Technological University Hyderabad, **B.Tech. in Artificial Intelligence and
Data Science, Course Structure and Syllabus (R22 Regulations)**, 145 pages.

Source: https://jntuh.ac.in/uploads/academics/R22B.Tech.AIDSCourseStructureSyllabus1.pdf
(a copy is in `data/document.pdf`, so the project runs offline)

Why this document: the brief suggested the AICTE model curriculum. The AICTE site blocked
automated download from my machine, so I used a real public university syllabus instead, which
the brief allows. It is dense with tables, course codes, credits and text books, so it is a
hard document to search, which is the point.

## What it does

1. Reads the PDF page by page and cuts it into overlapping chunks, keeping the page number.
2. Ranks every chunk against your question with BM25, a keyword scoring formula.
3. Sends the best 6 passages to a local model (`llama3.2:3b`, 3 billion parameters, under the
   4 billion limit) and asks for an answer with page numbers after each fact.
4. Shows the answer with the pages it used. If the document does not contain the answer, the
   model replies "Not found in the document."

No API key, no cloud model, no internet at question time.

---

## Run it in under 10 minutes (Windows)

You need: Windows 10 or 11, 8 GB RAM, about 3 GB free disk, and internet for the one time
download.

**Step 1. Install Python 3.10 or newer.** https://www.python.org/downloads/
On the first screen tick **Add python.exe to PATH**.

**Step 2. Install Ollama.** https://ollama.com/download
It installs and starts running in the background. Nothing else to configure.

**Step 3. Get this folder and run `setup.bat`** (double click it). It installs the one Python
package (`pypdf`) and pulls the model, about 2 GB. Takes 3 to 5 minutes on a normal connection.

**Step 4. Double click `run_app.bat`.** Your browser opens at http://localhost:8000
Type a question, press Ask. The answer appears with the pages it used.

That is it. If you prefer the command line:

```
python ask.py "How many credits does Project Stage II carry?"
python ask.py "Which topics are in Unit III of Introduction to Data Science?" --show-passages
```

**Run the evaluation (Part B):**

```
python measure.py
```

This asks all 25 test questions twice, once with 1200 character chunks and once with 600
character chunks, and writes the score sheets into `evaluation/`. It takes about 10 to 15
minutes, mostly model thinking time. `run_eval.bat` does the same thing by double click.

---

## Files

| File | What it is |
|---|---|
| `rag.py` | All the logic: read PDF, chunk, BM25 search, prompt, call Ollama, return answer plus pages |
| `ask.py` | Ask one question from the command line |
| `webapp.py` | The demo screen, plain Python standard library, no framework |
| `measure.py` | Runs the 25 test questions and writes the score sheets |
| `data/document.pdf` | The syllabus document, 145 pages |
| `data/eval_questions.csv` | The 25 test questions, gold answers and the page each answer is on |
| `evaluation/` | Score sheets, the before and after table, and the failure analysis |
| `universities/` | Part C, the scored list of 25 private universities |
| `pitch/pitch_script_3min.md` | Part D, the 3 minute pitch |
| `WALKTHROUGH.md` | Plain language explanation of every part, for the live call |
| `NOTES_tools_time_week1.md` | One page: tools used, time spent, what I would build in week one |

---

## Honest limits

These are real, not disclaimers.

1. **The model level numbers need the model installed.** Answer accuracy, response time, memory
   and hallucination rate are produced by running `measure.py` with Ollama on the machine. Those
   commands and the expected runtime are above, and the sheet in `evaluation/` keeps them
   separate from the numbers that were measured without the model instead of blending the two.
   `temperature` is set to 0 in `rag.py`, which is what keeps the answers repeatable.
2. **Retrieval accuracy was measured without the model.** `python measure.py --retrieval-only`
   checks only whether the gold page was inside the 6 retrieved passages. That runs in seconds
   and needs no model, so the retrieval numbers are reproducible by anyone. Answer accuracy,
   response time, memory and hallucination rate need the model installed.
3. **BM25 is keyword search, not embeddings.** A question that uses different words from the
   document ("who runs the university" instead of "Vice-Chancellor") will not find the passage.
   That is the biggest known weakness and the first thing in the failure list.
4. **One document only.** Pointing it at another PDF means replacing `data/document.pdf`.
5. **The 3B model is small.** It reads tables badly and does arithmetic badly. Both show up in
   the failure list, which is the honest way to report a small model.
