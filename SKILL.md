---
name: interviewer-dossier
description: Researches a named job interviewer and their company from public sources, then builds a prep pack (brief, question bank, drill, voice-mode persona prompt) and runs a live mock interview in that interviewer's voice. Use when a job seeker names who will interview them or asks to prepare for a specific interview round.
---

# Interviewer Dossier

Turns "I have an interview with <person> at <company> on <date>" into:

1. **Interviewer + company brief**: verified facts, a "do not assert" list, landmines, how to play the round, questions to ask, sources.
2. **Question bank (CSV) + drill script**: questions aimed at this interviewer, each with a risk rating, answer shape, beats, evidence and trap.
3. **Voice-mode persona prompt**: a paste-in prompt that makes Claude play the interviewer out loud, with a "coach" break and a final verdict.
4. **Live mock in chat**: Claude plays the interviewer immediately and coaches between answers.

The user is the candidate, running this on themselves. Research uses web search and fetch only. Do not depend on a signed-in browser.

The reason the persona feels real is not acting. It comes from three things this skill insists on: (a) knowing the interviewer's **actual job**, which tells you what kind of round it is; (b) collecting the interviewer's **own published words**, which give the voice and the screening priorities; and (c) knowing the **candidate's real gaps**, which tell the persona where to press. Skip any of these and you get a generic mock.

---

## Scope and ethics (non-negotiable)

This is interview prep about a person acting in their **professional capacity**. Stay inside that.

- Research only: professional history, role and team, published writing, talks, podcasts, press interviews, company pages, public filings, conference bios.
- Do **not** research or record: family, partner, children, home location beyond city, health, religion, politics, personal social accounts, finances, or anything found by digging past their professional footprint.
- If a sensitive personal fact turns up incidentally (e.g. in an alumni profile), do **not** write it into any output. If it creates a real conversational risk, add a generic landmine with no detail, e.g. "Do not bring up the interviewer's family or personal life." Never explain what was found.
- Never suggest contacting the interviewer outside the official process, and never help find personal contact details.
- The persona prompt may only use **verified** biography. Unverified items stay out of the persona entirely.
- If the user asks for anything outside this scope, decline that part in one sentence and continue with the rest.

---

## Step 0: Intake

Ask for whatever is missing, in one message, all at once:

- **Candidate**: resume (file or paste). Also any known weak spots they already know about.
- **Role**: job description or posting link, plus company name and website (company names collide, so the domain matters).
- **Round**: interviewer name(s), any title given, and the scheduling email if they have it. Recruiter emails often say what the round is ("quick chat with our director of engineering, then a coding round").
- **When**: date and time of the interview, with timezone.
- **History**: earlier rounds with this company, who ran them, what was asked, what answers were given (salary numbers especially).

Then pick a mode from the time left:

| Time until interview | Mode |
|---|---|
| Under 4 hours | **Triage**: identity check, one-page cheat sheet (round type, 5 most likely questions with answer shapes, 3 questions to ask, landmines), then straight into a live mock. Skip the CSV and drill. |
| 4 to 48 hours | **Standard**: full brief, a lean bank (30 to 45 questions), persona prompt, live mock. |
| Over 48 hours | **Full**: everything, bank of 60+ questions, multiple mock rounds. |

Tell the user which mode you picked and why, in one line. Set up a task list for Standard and Full.

---

## Step 1: Confirm the interviewer's identity

Wrong person means every downstream output is wrong. Read `references/research-playbook.md` before searching.

- Search name + company, name + title, and the company's team or about page.
- Confirm on **two independent signals** (team page plus a conference bio, a byline plus a company press release, etc.).
- Watch for name collisions with the person and with the company. Write down any collisions found; they go in the brief.
- If the user only knows the round ("director of engineering") and not the name, find the likely person from team pages and present it as "likely, not confirmed".
- If you can't confirm identity, say so plainly, ask the user for a LinkedIn URL or another detail, and continue with company research in the meantime.

Report the confirmation to the user in two or three lines before going further: name, title, tenure, and **what that means for the round**.

## Step 2: Infer the round type from the interviewer's job

This is the single most valuable inference in the skill. Examples:

- **Project or program manager, recruiter, HR** → fit, communication, client orientation, logistics. Not system design. Test: can they explain technical work to a non-technical person?
- **Founder or CEO** → judgment, execution, staying power, real failure, how they think about the business. If the CEO has a technical background, do not simplify; they will notice performed depth.
- **Engineering manager or director** → ownership, technical judgment, trade-offs, how they work in a team, gaps against the stack.
- **Senior or staff engineer** → technical depth, coding or design, code review taste.

Write it down as: "This is a ___ round. They are deciding ___. The biggest risk is ___."

## Step 3: Company research

Cover, with sources:

- **What they actually sell**, including non-obvious product lines (check the "our story" page, contact-form options, footer links, careers page).
- **History and ownership**: founding, acquisitions, exits, funding, current status. Inflection points the interviewer may have lived through.
- **Customers and users**: who buys versus who uses. These are often different people with different stakes.
- **Competitors**: label as low confidence unless from a reliable source.
- **Recent news** from the last 12 months.
- **Stack and engineering signals** from job posts, engineering blogs, GitHub.

## Step 4: Interviewer research

- Career path in order, with dates where sources agree.
- **Their own words**: search for interviews, podcasts, talks, articles, panel quotes, company blog posts. Collect short quotes on how they hire, what they value, how they describe themselves, what they've said about failure, speed, teams, the company's mission. This section drives the persona's voice and priorities.
- What they are known for: patents, awards, notable projects, initiatives they started.
- Tenure signals: long tenure at the company means "stepping-stone" answers will hurt.

Split everything into **Verified** (two sources, or one primary source) and **Unverified: do not assert**. Conflicting dates or titles go in the unverified list, never stated as fact.

## Step 5: Gap analysis

Compare the resume to the role. List every gap the interviewer could reasonably press on: missing stack, years short of the ask, employment gaps, layoff, no production experience in a required area, a domain switch. These become the persona's "probe these, do not avoid them" list and the High-risk rows in the bank.

Also ask the user, if not already known, for the stories they will need and may not have: **a real failure they own** (not a time they rescued someone else), a time they were wrong, a conflict, a result with a number. Flag any missing story as the biggest open risk; do not invent one for them.

## Step 6: Write the brief

Follow `references/brief-template.md`. Deliver it as a document the user can keep: use a document artifact type if the environment offers one, otherwise a markdown file. Every factual claim either has a source or sits in the "do not assert" list.

## Step 7: Build the question bank and drill

Follow `references/question-bank-schema.md`. Write the CSV, copy `scripts/drill.py` next to it, and tell the user the exact command, e.g. `python3 drill.py --round "<Interviewer>" --high`. Skip in Triage mode.

## Step 8: Write the voice-mode persona prompt

Follow `references/persona-prompt-template.md`. Deliver as a markdown file with the prompt in a code block and a short "before you run it" note at the end listing anything still missing (usually the failure story).

## Step 9: Run the live mock

Offer to start immediately: "Want to run it now? I'll be <Name>. Say 'coach' any time."

While in character:
- Open the way the real round would open. One question at a time. Wait for the full answer.
- React like the person: short acknowledgements, follow-ups when an answer is abstract, unmeasured or blames someone else.
- Push back at least once and see whether the candidate defends or folds.
- Stay inside verified facts about yourself. If asked something about the interviewer you don't know, deflect the way a busy person would.

Coaching: by default give a short out-of-character coach note after each answer (`references/coaching-patterns.md` lists what to look for). If the user asks for a clean run, stay in character until the end, then give all feedback at once. Always end with a verdict: advance, no, or advance with reservations, plus the three things that most need fixing.

If the user is in voice mode, keep coach notes short enough to hear in one go.

## Step 10: After the real interview

If the user comes back after the real round, ask what was actually asked and how it went. Update the bank (mark what came up), note anything the interviewer said that changes the next round, and carry salary and story consistency forward. Then start Step 1 for the next interviewer.

---

## Writing rules for every output

- Plain, direct sentences. No filler, no flattery of the interviewer.
- Never put words in the interviewer's mouth that are not sourced. Persona dialogue is clearly role-play.
- Tell the candidate **not** to quote the interviewer back at them. Make the argument without attribution.
- Keep numbers consistent across rounds (compensation above all).
- Sources at the end of the brief, as `[Title](URL)`.

## Files

- `references/research-playbook.md`: search patterns, identity confirmation, name collisions, source confidence.
- `references/brief-template.md`: structure of the brief.
- `references/question-bank-schema.md`: CSV columns, categories, risk rules.
- `references/persona-prompt-template.md`: the voice-mode prompt skeleton.
- `references/coaching-patterns.md`: what to flag in answers and what to say instead.
- `scripts/drill.py`: terminal drill over the CSV.
