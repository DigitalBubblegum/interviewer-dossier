# Question bank schema

File: `<company>-question-bank.csv`, UTF-8, all fields quoted. Write it with Python's `csv` module, not by hand.

## Columns

| Column | Content |
|---|---|
| `id` | Integer, unique, sequential across all rounds. Append new rounds; never renumber. |
| `category` | `<Interviewer first name>: <topic>` for interviewer-specific rows (e.g. `Sarita: Failure`), or a plain topic for general rows (`Background`, `Stack gap`, `Logistics`). The drill filters on the prefix. |
| `risk` | `High`, `Medium` or `Low`. |
| `question` | As the interviewer would actually say it, in their register. |
| `answer_structure` | The shape in a few words, e.g. "Situation, my mistake, cost, what I changed" or "Honest gap, then evidence I close gaps fast". |
| `answer_beats` | The answer content as beats separated by ` | `. Use the candidate's real facts. Where a story is missing, write `[CANDIDATE TO SUPPLY: ...]`, never invent one. |
| `evidence` | The resume facts or numbers the answer rests on. |
| `trap_or_note` | What goes wrong on this question, and anything to avoid. |

## Risk rules

- **High**: touches a known gap (stack, years, employment gap, layoff), asks for failure or conflict, compensation, or is something this interviewer is on record caring about.
- **Medium**: likely and answerable but easy to ramble on.
- **Low**: warm-ups and logistics.

## Mix

Standard mode, 30 to 45 rows. Full mode, 60+ rows. Roughly:
- 40% interviewer-specific (from their role, their own words, the round type)
- 25% gaps and hard questions
- 20% background and motivation ("why this company" must use something specific from the research)
- 15% logistics, compensation, closing ("anything else you'd like us to know" always included, with a planned answer, never "no, I think we covered it")

## Drill

Copy `scripts/drill.py` into the same folder as the CSV. Commands:

```
python3 drill.py --csv <company>-question-bank.csv --round Sarita --high
python3 drill.py --csv <company>-question-bank.csv --weak
```
