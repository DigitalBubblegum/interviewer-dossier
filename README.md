# interviewer-dossier

A Claude skill that researches a named job interviewer and their company from public sources, then builds a prep pack and runs a mock interview in that interviewer's voice.

## What it produces

1. **Interviewer + company brief**: verified facts, a "do not assert" list, landmines, how to play the round, questions to ask, sources.
2. **Question bank (CSV) + `drill.py`**: interviewer-specific questions with risk rating, answer shape, beats, evidence and traps.
3. **Voice-mode persona prompt**: paste into Claude voice mode; say "coach" to break character.
4. **Live mock in chat**, ending with an advance / no / reservations verdict.

## Install

Add the `interviewer-dossier` folder as a skill in Claude (zip it with `SKILL.md` inside the folder, or upload through your Claude skills settings).

## Use

> "I have a second-round interview with <Name>, <Title> at <Company>, on <date>. Here's my resume and the JD."

The skill asks for anything missing, picks a mode based on time left (triage under 4 hours, standard, or full), and works through research, brief, question bank, persona prompt and mock.

## Drill

```
python3 scripts/drill.py --csv <company>-question-bank.csv --round <InterviewerFirstName> --high
python3 scripts/drill.py --csv <company>-question-bank.csv --weak
```

## Scope

Professional, public information only. The skill does not research family, personal life, home location, or personal social accounts, and never helps contact an interviewer outside the official process.

## Layout

```
SKILL.md
references/
  research-playbook.md
  brief-template.md
  question-bank-schema.md
  persona-prompt-template.md
  coaching-patterns.md
scripts/
  drill.py
```

## License

MIT. See `LICENSE`.
