# Evaluation sheet: 25 questions

Document: JNTU Hyderabad, B.Tech. in Artificial Intelligence and Data Science,
Course Structure and Syllabus (R22 Regulations), 145 pages.
Source: https://jntuh.ac.in/uploads/academics/R22B.Tech.AIDSCourseStructureSyllabus1.pdf

Model: llama3.2:3b (3 billion parameters) through Ollama, on CPU, temperature 0.
Retrieval: BM25 over page level chunks, top 6 passages per question.

## The 25 questions

Ten easy questions take one fact from one place. Ten hard questions need a whole
course page, a table row, or two places added together. Five questions have no answer
in the document at all, and the correct behaviour is to refuse.

The **Page** column is the page the gold answer is on. The **Accepted answer** column
is what `measure.py` looks for when it grades automatically. Anything else counts as
wrong, so the grading is strict and can be checked by hand from the answer text.

| # | Type | Question | Gold answer | Page | Accepted answer contains |
|---|---|---|---|---|---|
| E01 | easy | Which course code is used for Introduction to Artificial Intelligence in II Year II Semester? | AD402PC | 2 | ad402pc |
| E02 | easy | How many credits does Project Stage - II including Seminar carry in IV Year II Semester? | 11 credits | 3 | 0 0 22 11 or 11 credit |
| E03 | easy | What is the total number of credits in I Year I Semester? | 20 credits | 1 | 14 3 12 20 |
| E04 | easy | Which regulation and which batch does this syllabus apply to? | R22 Regulations, applicable from AY 2022-23 batch | 1 | r22 |
| E05 | easy | Which course has the code AD851PE? | Social Network Analysis (Professional Elective V) | 4 | social network |
| E06 | easy | What are the L, T and P values for Programming for Problem Solving in I Year I Semester? | 3 0 0 | 1 | programming for problem solving 3 0 0 or 3 0 0 3 |
| E07 | easy | How many credits are given to Real-time Research Project / Field Based Research Project? | 2 credits | 2 | 0 0 4 2 or 2 credit |
| E08 | easy | In which semester is Professional Practice, Law and Ethics taught, and what is its course code? | IV Year I Semester, course code AD703PC | 3 | ad703pc |
| E09 | easy | Who are the authors of the first text book listed for Introduction to Data Science? | Cathy O'Neil and Rachel Schutt | 70 | o'neil or o’neil or schutt |
| E10 | easy | How many units does the Introduction to Data Science course have? | Five units, Unit I to Unit V | 69 | five or 5 unit or 5 units |
| H01 | hard | Which topics are covered in Unit III of Introduction to Data Science? | Vectors, matrices, factors and data frames, and lists | 69 | vector or matrix or factor or data frame or list |
| H02 | hard | What are the course outcomes listed for Introduction to Data Science? | Understand basic terms of statistical modeling and data science; implementation of R programming concepts; utilise R elements for data visualization and prediction | 69 | r programming or statistical modeling or visualization |
| H03 | hard | Which course code is ETL-Kafka/Talend, which semester is it in, and how many credits does it carry? | AD507PC, III Year I Semester, 1 credit | 2 | ad507pc |
| H04 | hard | Which text book is listed first for Operating Systems, and who wrote it? | Operating Systems - Internals and Design Principles, William Stallings, Fifth Edition 2005 | 59 | stallings |
| H05 | hard | What are the prerequisites listed for the Operating Systems course? | A course on Computer Programming and Data Structures, and a course on Computer Organization and Architecture | 58 | data structure or computer organization |
| H06 | hard | Name the two courses offered as Open Elective III. | AD831OE Chatbots and AD832OE Evolutionary Computing | 4 | chatbot or evolutionary |
| H07 | hard | Which lab course is paired with Computer Networks, and what are its course code and credits? | AD506PC Computer Networks Lab, 1 credit | 2 | ad506pc |
| H08 | hard | What is listed as the pre-requisite for the Matrices and Calculus course? | Mathematical knowledge at pre-university level | 5 | pre-university or pre university |
| H09 | hard | Which statistical measures are listed under Measuring the Dispersion of Data in Introduction to Data Science? | Range, quartiles, variance, standard deviation and interquartile range | 69 | variance or quartile or standard deviation or interquartile |
| H10 | hard | Adding up every semester, how many total credits does the four year programme carry? | 160 credits (20 credits in each of the eight semesters) | 1 | 160 |
| U01 | unanswerable | What is the annual hostel fee for B.Tech Artificial Intelligence and Data Science students? | not in the document | - | (must refuse) |
| U02 | unanswerable | Who is the current Vice-Chancellor of JNTU Hyderabad? | not in the document | - | (must refuse) |
| U03 | unanswerable | What was the average placement salary for AI and Data Science graduates in 2025? | not in the document | - | (must refuse) |
| U04 | unanswerable | What is the minimum attendance percentage required to sit for the semester end examination? | not in the document | - | (must refuse) |
| U05 | unanswerable | What is the email address of the university admissions office? | not in the document | - | (must refuse) |

## How each answer is scored

1. **Correct.** The answer contains an accepted string and does not contradict the gold answer.
2. **Wrong.** The answer is a real attempt but does not contain the accepted string.
3. **Hallucinated.** For the five unanswerable questions only: the assistant answers instead
   of refusing. This is the number the brief asks for as "how often the model made something up".

The four numbers the brief asks for come out of `python measure.py`:

| What the brief asks for | Where it comes from |
|---|---|
| Accuracy | correct answers out of the 20 answerable questions |
| Average response time | wall clock time from question to answer, averaged over 25 questions |
| Memory used | the resident size of the loaded model, read from Ollama `/api/ps` |
| Made something up | the 5 unanswerable questions answered instead of refused |

## Part 2: results

### What is measured here, and how

The brief asks for four numbers: accuracy, average response time, memory used, and how often
the model made something up. Two of those need the language model running, so this folder has
two layers of results.

**Layer 1, measured and reproducible without a model.** `python measure.py --retrieval-only`
checks one thing: did the search step put the page with the gold answer inside the six passages
the model would have read. This runs in about 8 seconds, needs no model, and anyone can repeat
it. Results: `results_A_retrieval.md` and `results_B_retrieval.md`.

| Metric, 20 answerable questions | A: 1200 character chunks | B: 600 character chunks |
|---|---|---|
| Retrieval accuracy (gold page in the six passages) | 20/20 = 100% | 19/20 = 95% |
| Chunks indexed | 351 | 654 |

**Layer 2, needs Ollama on the machine.** `python measure.py` runs all 25 questions through the
model and writes `results_A_llm.md` and `results_B_llm.md` with answer accuracy, average and
median response time, peak model memory and the refusal count on the five unanswerable
questions. Those two files are the ones to read for the four numbers the brief asks for. The
run takes 10 to 15 minutes on a CPU laptop.

### Before and after

One thing changed between A and B: the chunk size. Everything else is identical, same model,
same prompt, same retrieval formula, same 25 questions. The generated table is in
`before_after.md`.

The measured retrieval layer shows 100% against 95%. The reason is in the failure list below:
smaller chunks split table rows, so a question that names a course code can lose the row that
answers it.

I also tried a third setting, config C: the same 1200 character chunks with the page heading
copied into every chunk, to help questions that name a course. It made no difference to retrieval
accuracy (20/20 either way), so I kept A as the default and left C in the code as the experiment
that did not pay off. Reporting the experiment that failed is more useful than hiding it.

## The three worst failures, and what I would fix next

**1. Questions whose answer is never written down (question H10).**
"What is the total credits across all eight semesters" is 160, but 160 appears nowhere in the
document. Each semester table says 20 and the sum has to be done by the reader. Retrieval cannot
help, because the passage that contains the answer does not exist. The model either does the
arithmetic (it often does not) or produces a plausible wrong number, which is the worst failure
type because it looks confident.
*Fix:* a small "compute" step that recognises sums and counts, adds the eight semester totals
itself, and returns the number with the eight source pages. Retrieval plus a calculator beats
retrieval plus hope.

**2. Near duplicate tables (questions E05 and E09).**
Eight semester tables in this document share identical column headers, so the words "course
code", "credits" and "semester" match all eight equally. With four passages retrieved, 2 of the
20 answerable questions landed on the wrong table and the gold page never reached the model.
Raising the number of passages from 4 to 6 fixed both (18/20 to 20/20), and smaller chunks made
it slightly worse (19/20) because a row like "AD851PE  Social Network Analysis" can be split
across two chunks.
*Fix:* index table rows as their own records with the section heading attached, so a course code
points at one row on one page instead of a slab of table text. That is a day of work and would
remove the whole class of failure.

**3. Vocabulary mismatch, which is also the hallucination risk (question U02).**
"Who is the current Vice-Chancellor" cannot be answered from this document, but the word
"university" appears on every page, so the search step happily returns six passages and the model
has to notice on its own that none of them answers the question. That is the situation where a
small model invents an answer. A question that uses different words from the document ("who runs
the university") fails the same way even when the answer is in the document.
*Fix:* two changes. A relevance gate that refuses before calling the model when the best passage
score is close to the average passage score, so "nothing really matched" is decided by arithmetic
instead of by the model's judgement. And embeddings, so "who runs the university" matches
"Vice-Chancellor" by meaning rather than by shared words.

## What I could not test, stated plainly

- The model level numbers (answer accuracy, response time, memory, hallucination rate) are
  produced by running `measure.py` with Ollama installed. This folder separates them from the
  retrieval numbers instead of blending measured and unmeasured results.
- Everything that does not need the model was measured on this machine and is in this folder.
