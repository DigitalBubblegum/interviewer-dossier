#!/usr/bin/env python3
"""
Interview drill over a question-bank CSV.

Usage:
    python3 drill.py --csv bank.csv                   # everything, random order
    python3 drill.py --csv bank.csv --round Sarita    # rows whose category starts with "Sarita"
    python3 drill.py --csv bank.csv --high            # only High-risk rows
    python3 drill.py --csv bank.csv --cat Failure     # category contains "Failure"
    python3 drill.py --csv bank.csv --n 15            # stop after 15
    python3 drill.py --csv bank.csv --weak            # only rows you marked weak

If --csv is omitted, the first *question-bank*.csv in this folder is used.

In the drill:
    ENTER  reveal the answer
    w      mark weak (saved next to the CSV)
    s      skip
    q      quit
"""
import argparse, csv, glob, os, random

HERE = os.path.dirname(os.path.abspath(__file__))


def wrap(text, width=84, indent="  "):
    out = []
    for chunk in text.split(" | "):
        line = indent
        for word in chunk.split():
            if len(line) + len(word) + 1 > width:
                out.append(line)
                line = indent + word
            else:
                line = line + (" " if line.strip() else "") + word
        out.append(line)
        out.append("")
    return "\n".join(out).rstrip()


def find_csv(path):
    if path:
        return path
    hits = sorted(glob.glob(os.path.join(HERE, "*question-bank*.csv")))
    if not hits:
        raise SystemExit("No CSV found. Pass --csv <file>.")
    return hits[0]


def main():
    p = argparse.ArgumentParser(add_help=False)
    p.add_argument("--csv", default=None)
    p.add_argument("--round", default=None)
    p.add_argument("--high", action="store_true")
    p.add_argument("--cat", default=None)
    p.add_argument("--n", type=int, default=0)
    p.add_argument("--weak", action="store_true")
    p.add_argument("-h", "--help", action="store_true")
    a = p.parse_args()
    if a.help:
        print(__doc__)
        return

    path = find_csv(a.csv)
    weak_file = os.path.splitext(path)[0] + ".weak.txt"
    with open(path, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    if a.weak:
        ids = set(open(weak_file).read().split()) if os.path.exists(weak_file) else set()
        rows = [r for r in rows if r["id"] in ids]
    if a.round:
        rows = [r for r in rows if r["category"].lower().startswith(a.round.lower())]
    if a.high:
        rows = [r for r in rows if r["risk"].lower() == "high"]
    if a.cat:
        rows = [r for r in rows if a.cat.lower() in r["category"].lower()]
    if not rows:
        print("No questions matched those filters.")
        return

    random.shuffle(rows)
    if a.n:
        rows = rows[: a.n]

    total, weak = len(rows), []
    bar = "=" * 86
    print(f"\n{bar}\n  DRILL  |  {total} questions  |  ENTER=reveal  w=weak  s=skip  q=quit\n{bar}")

    for i, r in enumerate(rows, 1):
        print(f"\n\n[{i}/{total}]  {r['category']}  ({r['risk']} risk)\n")
        print(f"  Q{r['id']}.  {r['question']}\n")
        print("  " + "-" * 40)
        print("  Say your answer OUT LOUD before revealing.")
        c = input("  > ").strip().lower()
        if c == "q":
            break
        if c == "s":
            continue
        print(f"\n  SHAPE: {r.get('answer_structure', '')}\n")
        print(wrap(r.get("answer_beats", "")))
        print(f"\n  EVIDENCE: {r.get('evidence', '')}")
        print(f"  WATCH:    {r.get('trap_or_note', '')}")
        print("\n  " + "-" * 40)
        c2 = input("  ENTER=next, w=mark weak, q=quit  > ").strip().lower()
        if c2 == "w":
            weak.append(r["id"])
        if c2 == "q":
            break

    if weak:
        existing = set(open(weak_file).read().split()) if os.path.exists(weak_file) else set()
        allweak = sorted(existing | set(weak), key=lambda x: int(x) if x.isdigit() else x)
        with open(weak_file, "w") as f:
            f.write(" ".join(allweak))
        print(f"\n\n  Marked weak this session: {', '.join(weak)}")
        print(f"  Weak list saved ({len(allweak)} questions). Re-drill: python3 drill.py --csv {os.path.basename(path)} --weak\n")
    else:
        print("\n\n  Nothing marked weak. Either you're ready or you're being generous with yourself.\n")


if __name__ == "__main__":
    main()
