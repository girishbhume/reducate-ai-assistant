# Walkthrough

Everything in this project, in plain language, so I can explain any line on a call.

## The idea in one paragraph

The document is 145 pages. A 3 billion parameter model cannot read 145 pages, and even if it
could, it would make things up. So the work is split in two. First, a search step finds the six
small pieces of the document that are most likely to contain the answer. Second, the model is
only allowed to read those six pieces and is told to say "Not found in the document" if the
answer is not in them. That is the whole design. Search keeps it accurate, the model keeps it
readable, and the page number on every answer is what makes it checkable.

## The five files

### `rag.py` (the engine, about 200 lines)

Read it top to bottom. It runs in this order.

**Constants at the top.** `PDF_PATH` is the document. `DEFAULT_MODEL` is `llama3.2:3b`, which is
3 billion parameters, under the 4 billion limit in the brief. `OLLAMA_URL` is `localhost:11434`,
the port Ollama listens on. `NOT_FOUND` is the exact sentence the assistant must say when the
answer is missing. `STOPWORDS` are words like "the" and "what" that carry no meaning for search.
`CONFIGS` holds the two settings we compare in Part B. `JUNK` is a pattern that deletes the
running header and footer ("R22 B.Tech. AI & DS Syllabus", "Page 40 of 145") because they repeat
on all 145 pages and would otherwise pollute the search.

**`read_pdf()`** opens the PDF with `pypdf` and returns a list of (page number, text). The page
number is kept from the start, which is why every later answer can cite a page.

**`split_page()`** cuts one page into chunks of about 1200 characters. Two details matter.
It cuts between lines and never inside a line, so a table row like
"AD402PC  Introduction to Artificial Intelligence" stays in one piece. And chunks overlap by
200 characters, so an answer that sits on a boundary is still complete in one chunk.

**`page_heading()` and `build_chunks()`** put the page heading in front of every chunk when
config C is used. It is an experiment, explained in the evaluation folder.

**`tokenize()`** lowercases text, drops punctuation and stopwords, and removes a trailing "s" so
"credits" and "credit" match. That is the only text processing in the project.

**`class Index`** is BM25, the same family of formula search engines used before neural search.
Three numbers decide a chunk's score: how often the query words appear in the chunk (term
frequency), how rare those words are across the whole document (inverse document frequency), and
how long the chunk is (length normalisation, `b = 0.75`). A word that appears in one page only
counts far more than a word that appears on every page. That is why "AD402PC" is a strong signal
and "course" is a weak one.

**`get_index()`** builds the index once and saves it to `.index/` with `pickle`, so the second
question starts instantly instead of re-reading 145 pages.

**`ollama_running()` and `call_ollama()`** talk to Ollama over plain HTTP with `urllib`, which is
in the Python standard library. `call_ollama` sends the prompt, sets `temperature` to 0 so the
same question gives the same answer twice, and sets `num_ctx` to 4096 tokens so six passages plus
the question fit comfortably. No API key, no account, no internet.

**`model_memory_gb()`** asks Ollama `/api/ps` how much RAM the loaded model is using. That is the
memory number in the results, measured by the runtime rather than estimated by me.

**`build_prompt()`** puts the six passages in a template with four rules: use only the passages,
put the page number in brackets after every fact, say "Not found in the document" if the answer
is missing, stay under 80 words. The rules are the guardrail. The page numbers in the answer come
from the `[page N]` marker the prompt puts in front of each passage.

**`extractive_answer()`** is the fallback when Ollama is not running: it quotes the best passage
instead of asking the model. That is how the app still demonstrates something without a model.

**`answer()`** is the one function the rest of the project calls. It retrieves, refuses early if
nothing matched at all, otherwise calls the model, and returns the answer, the sources, the
latency and the mode. Everything else is presentation.

### `ask.py` (30 lines)

One question from the command line. `--config B` switches chunk size, `--show-passages` prints the
retrieved text so you can see what the model was given, `--no-llm` quotes the passage instead.

### `webapp.py` (the demo screen)

A single page served by Python's built in `http.server`. No Flask, no Streamlit, no framework, so
there is nothing to install and nothing to break. Two endpoints: `/` returns the page, `/api/ask`
takes a question and returns JSON. The page shows the answer, the mode, the time, the memory and
the passages with page numbers. The index is built once when the server starts, so questions are
fast.

### `measure.py` (Part B)

Runs all 25 questions through the pipeline and writes the score sheets. It grades each answer
against the `accept` column in `data/eval_questions.csv`: the answer is correct if it contains one
of the accepted strings. Unanswerable questions are correct only if the assistant refused. Then it
writes a markdown sheet per config and the before and after table.

`python measure.py --retrieval-only` is the mode that needs no model: it checks only whether the
gold page was inside the six retrieved passages. That number is reproducible by anyone in seconds.

### `data/eval_questions.csv`

The 25 questions: 10 easy, 10 hard, 5 whose answer is not in the document. Each row has the
question, the gold answer, the page the gold answer is on, and the strings that count as correct.
I wrote these by reading the document, not by asking a model to write them.

## The three settings that matter

1. **Chunk size, 1200 against 600.** Small chunks mean sharper matching but a passage can be split
   mid table. Large chunks mean more context but more noise. That is the one thing Part B changes.
2. **top_k = 6.** How many passages the model reads. Six was chosen because retrieval accuracy
   with 4 was 18 out of 20 and with 6 it was 20 out of 20. Above 6 it stopped improving.
3. **temperature = 0.** Deterministic answers. Same question, same answer, which is required if
   you are going to put a number in a report.

## Why BM25 and not embeddings

Embeddings would handle paraphrases better, but they need a 400 MB model download and PyTorch,
which makes the "runs in 10 minutes" promise much harder on a normal laptop. BM25 needs no model,
no download and no GPU, and every ranking decision can be explained in one sentence. The trade
off is real and it is in the failure list: a question worded very differently from the document
will miss.

## What I could not test

- The model run itself, on a machine that did not have Ollama installed. The evaluation sheet
  marks those columns clearly. Everything that does not need the model, including retrieval
  accuracy on all 25 questions, was measured.
- Windows specific behaviour. The code uses no Windows-only calls, but I have not run
  `setup.bat` on a fresh Windows machine.
- A second document. The pipeline is document agnostic but only one document has been tested.

## If they ask me

**Why 3B and not a bigger model?** The brief caps it at 4B. `llama3.2:3b` is the largest common
model that still runs comfortably on a laptop CPU with 8 GB RAM, and it is good at following the
"only use these passages" instruction.

**Why does the page number appear in the answer?** Because the prompt puts `[page N]` in front of
every passage and asks for the page after every fact. The model copies the marker. If it invents a
page number, the UI shows the real retrieved pages next to the answer, so a wrong citation is
visible immediately.

**How do you know it is not making things up?** Two ways. The prompt forbids outside knowledge and
demands the exact refusal sentence. And five of the 25 questions have no answer in the document,
so the test measures refusal directly instead of hoping.

**What happens if the document is 1000 pages?** Indexing is linear, about 2 seconds per 100 pages.
The limit is the prompt, not the index: six passages is six passages whatever the document size.

**Why is BITS Pilani not number one in the university sheet?** Because the score is about fit for
an AI enabled campus, not about prestige. BITS is a small-town campus with a work-integrated AI
degree, so it loses on location and programme volume. The methodology page says this in one line.

**What is the weakest part?** Keyword retrieval. "Who runs the university" does not find
"Vice-Chancellor". Fixing that means embeddings, which is the first item in the failure list.
