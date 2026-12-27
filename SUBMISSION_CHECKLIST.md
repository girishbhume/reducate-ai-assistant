# Submission checklist

Everything below is either done in this folder or is something only you can do: your face on
camera, your Drive, your GitHub account. Do the ones marked YOURS before you press submit.

Deadline: Monday 28 December 2026. Earlier submissions are reviewed first.

## Before you upload: run the evaluation on your laptop

The model numbers in `evaluation/` are produced by running the model, and only you can run it on
your machine.

1. Double click `setup.bat` once. It installs pypdf and pulls `llama3.2:3b`, about 2 GB.
2. Double click `run_app.bat` and ask three questions. If you get answers with page numbers, the
   install is good.
3. Double click `run_eval.bat`. It takes 10 to 15 minutes. It writes
   `evaluation/results_A_llm.md`, `evaluation/results_B_llm.md` and updates
   `evaluation/before_after.md`.
4. Open `evaluation/results_A_llm.md` and read the four numbers at the top. If any of them looks
   wrong to you, fix the answer text in the sheet by hand and say so. Honest numbers score better
   than perfect ones.

If Ollama refuses to start, run `ollama serve` in PowerShell, leave that window open, and try
again in a second window.

## YOURS: the Google Drive folder

Name it exactly: **AI and Data Science Intern - Girish Bhume - Pune**

Put in it:

- `reducate-ai-assistant.zip` (this folder)
- `01_pitch_3min.mp4`, the 3 minute pitch from `pitch/pitch_script_3min.md`
- `02_interview_1min.mp4`, the 1 to 2 minute video interview, camera on, face visible
- Optional but it helps: a screenshot of the app answering one question, and a screenshot of the
  "not found" case

Right click the folder, Share, General access, **Anyone with the link**, Viewer. Then open the
link in a private window to prove it works. The brief asks for exactly this.

## YOURS: the two videos

**1. The 3 minute pitch.** Script is in `pitch/pitch_script_3min.md`. Screen record the app while
you talk, or talk to camera with the app on screen beside you. Do the "not found" question on
camera. Do not read the script word for word.

**2. The 1 to 2 minute interview.** Who you are, why this role, and the one thing you are most
proud of. Points to hit:

- Final year B.Tech CSE, Deogiri Institute, Chhatrapati Sambhajinagar.
- Why this role: I want to build AI that runs where the data already is, not demo it on a cloud API.
- The one thing I am most proud of: the refusal behaviour. Anyone can make a model answer. Making
  it say "not found in the document" and measuring how often it does that is the part that makes
  it usable inside a university.

## YOURS: GitHub

The brief asks for a repository whose README runs it in under 10 minutes. In PowerShell, inside
this folder:

```
git init
git add .
git commit -m "On-device syllabus assistant: local SLM, page citations, evaluation"
```

Create an empty public repo on github.com named `reducate-ai-assistant`, then:

```
git remote add origin https://github.com/girishbhume/reducate-ai-assistant.git
git branch -M main
git push -u origin main
```

Note: `data/document.pdf` is 1.7 MB, well under GitHub's limit, so it can be committed. Do not
commit the `.index` folder, it rebuilds itself. A `.gitignore` is already in this folder.

## YOURS: the form

https://docs.google.com/forms/d/e/1FAIpQLSdAr_F1twsF0rmRi3he10t8Df541QlSB4U7JFnW5VCXOWMtCw/viewform

Have these ready before you open it, because every field is mandatory and it will not save
halfway:

- Drive folder link, tested in a private window
- GitHub repo link
- 3 minute pitch video link
- 1 to 2 minute interview video link
- Three or four lines describing what you made and how. Use the 45 second version at the end of
  the pitch script, shortened.
- AI tools used and where: the table in `NOTES_tools_time_week1.md`. The hours in that table are
  my estimate of the work; change them to what you actually spent before you submit. If you used ChatGPT or
  Copilot for any step, add it to that table with the step named. Do not leave it out; the brief
  says AI tools are allowed, and getting caught hiding one is the only way this goes wrong.
- LinkedIn, GitHub, portfolio links
- Part time or full time, and the hours you can give. Part time is 5 hours a day Monday to Friday,
  full time is 9 to 5 Monday to Saturday.

## The five questions they will ask on the call, and where the answer is

| Question | Answer in |
|---|---|
| Why this model? | `WALKTHROUGH.md`, "If they ask me", first question |
| How do you know it is not making things up? | `evaluation/evaluation_sheet.md`, the five unanswerable questions, and the refusal count |
| What did you change and what happened? | `evaluation/before_after.md` |
| What is the weakest part? | `evaluation/evaluation_sheet.md`, the three worst failures |
| Why is this better than ChatGPT for a university? | `pitch/pitch_script_3min.md`, the three reasons at 0:50 |

Read `WALKTHROUGH.md` once, out loud, before the call. It is written to be spoken.
