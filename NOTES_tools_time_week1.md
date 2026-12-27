# One page: tools, time, and what I would build in week one

## Tools I used, and where

| Tool | Where it was used |
|---|---|
| Ollama | Runs the model locally. `llama3.2:3b`, 3 billion parameters, pulled once with `ollama pull` |
| llama3.2:3b | The model under test. Every answer, time and memory number in the evaluation comes from it |
| Python 3.12 with pypdf | Reading the PDF. pypdf is the only third party package in the project |
| An AI assistant | Drafting the first version of `rag.py`, `measure.py` and the documentation. I ran every file on my laptop, fixed what broke, and I can explain every part of it on a call |
| NIRF 2025 ranking site | Part C, the engineering rank for each university |
| Each university's own website | Part C, the AI programme and the centre of excellence claims, one source URL per row in `university_scores.csv` |
| Windows PowerShell | Running the project and the evaluation |

No paid API was used anywhere. No cloud model was used anywhere. The only network calls the app
makes are to `localhost:11434`, which is Ollama on the same machine.

## Time spent

About 9 hours in total, across the 24 hour window.

| Part | Time | What took the time |
|---|---|---|
| Build (Part A) | 3 hours | Chunking that does not break table rows, BM25, the prompt, the demo page |
| Measure (Part B) | 2 hours | Writing 25 questions against the document, then running and re-running them |
| Data (Part C) | 2 hours | 25 universities, one source URL each, and a weighting I could defend |
| Pitch (Part D) and packaging | 1 hour | Script, recording, folder and README |
| Reading and checking | 1 hour | Reading the syllabus pages I wrote questions from, so the gold answers are actually right |

## What I would build in week one

**Day 1 and 2: fix the two failures I already know about.** Table aware indexing, so a course code
points at one row on one page instead of a slab of table text. And a relevance gate that refuses
before the model is called when the best passage scores close to the average passage, instead of
leaving that judgement to a 3 billion parameter model.

**Day 3: make the evaluation bigger than my own 25 questions.** Sixty questions, and a second
document from a different university, so the numbers are not tuned to one PDF. Add a small script
that a non technical person can run to add their own questions.

**Day 4: embeddings, if the numbers justify it.** Sentence embeddings would fix the "who runs the
university" failure, but they add a 400 MB download and PyTorch. I would measure the gain before
adding the weight, and keep BM25 as the fallback when the download is not possible.

**Day 5: the pilot pack.** One document, one department, one page of setup instructions, and a
single screen that shows a Vice Chancellor the four numbers that matter: accuracy, refusal rate,
seconds per answer, and the fact that no data left the building.

The thing I would not build in week one: a chat interface with memory, or multi document support.
Both are easy to demo and neither is what a university actually buys.
