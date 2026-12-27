# Part D: 3 minute pitch

For a Vice Chancellor. Same script works for a CTO with the two bracketed lines swapped.
About 460 words, which is 2 minutes 50 seconds at a normal speaking pace. Do not read it off
the screen: learn the five beats, keep the numbers, and say it in your own words.

---

**[0:00] The hook**

"Sir, I want to ask you one question. When a faculty member uploads your internal question bank
to a free AI website to save an hour, where does that file go? Onto a server in another country,
and you will never see it again.

I built the alternative. It is running on this laptop, and it has no internet connection."

**[0:20] What it is**

"This is an AI assistant that answers questions from a document, and every answer shows the page
it came from. Watch. I am asking it about a 145 page syllabus. It gives me the answer, and here is
page 3, page 2, and the exact lines it used.

Now watch what happens when I ask something the document does not contain. It says: not found in
the document. It does not guess. That behaviour is the product, not a feature."

**[0:50] Why on device matters for your data**

"Three reasons, and the first one is not technology.

One. Compliance. Student records, exam papers, fee data, placement records: all of it is personal
data under India's data protection law. On a cloud AI, every question is a transfer of data to a
third party. Here nothing leaves the campus network. The model file sits on your server, the
documents sit on your server, and you can show an auditor exactly where both are.

Two. Cost. A cloud AI is billed per question, forever, and the bill grows with every student who
uses it. This runs on a machine you already own. Your hundred thousandth question costs the same
as your first one, which is close to zero.

Three. Control. No vendor can raise the price, change the model, or switch the service off. You
choose when to upgrade. That is a strange thing to hear from a software company, and it is the
reason universities should care."

**[1:50] What it means for your campus**

"Now put this inside your AI enabled campus. A faculty member asks 'what does the R22 regulation
say about the credits for project work' and gets the answer with the page number, in four seconds,
with no data leaving. A student asks about the exam pattern at eleven at night, and the answer is
still correct, because it comes from your handbook and not from the internet.

The same engine answers from your admission rules, your placement reports, your accreditation
files. One assistant, your documents, your server."

**[2:30] Proof, and the honest part**

"I tested it on 25 questions I wrote myself: ten easy, ten hard, five where the answer is not in
the document at all. [The numbers are on the sheet in front of you.] The failures are also on that
sheet: it cannot add up numbers that are never written down, and it cannot answer a question
worded completely differently from the document. I know exactly what to fix first, and it is a
week of work, not a year."

**[2:50] The ask**

"Give me one department, one document and thirty days. I will put this on your server, train two
faculty members to use it, and come back with the accuracy numbers on your own document, not on
mine. If the numbers are not there, you have lost thirty days and no money."

---

## Notes for delivery

- The demo is the strongest 30 seconds. Do the "not found" question on camera. It is the moment
  people believe it.
- Do not say "large language model" more than once. Say "small model running on this machine".
- If asked about cost, give a range, not a guess: a laptop class machine with 8 GB RAM runs it,
  and a campus server costs less than one year of a per seat cloud subscription.
- If asked about the model size: three billion parameters, under the four billion limit, and it
  runs on a CPU. That is why there is no GPU bill.

## 45 second version, for the form

I built a question answering assistant that runs fully on a laptop with no API key and no cloud
model. It reads a 145 page university syllabus, finds the passages that answer the question, and
answers with the page number for every fact. When the answer is not in the document it refuses
instead of guessing. I wrote 25 test questions, measured accuracy, response time, memory and
refusal rate, and changed the chunk size to compare before and after. The pitch is simple: a
university's documents and student data never leave the campus, and there is no per question
billing.
