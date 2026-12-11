"""Summarize the full-coverage coding of every verse that mentions women.

Usage:  python3 summarize_women.py [second coder's codes.txt]
Input:  data/coding/women_verses.csv, data/coding/women_codes.csv,
        data/coding/women_coder2_key.json
Output: data/women_rules.csv, data/chart_summary.csv and, with a second
        coder's file, data/coding/women_agreement.csv plus Cohen's kappa

Code format: see CODEBOOK.md ("Hand coding"). Christianity is the New
Testament only, so laws in the Torah aren't counted a second time through the
Old Testament.
"""

import csv
import json
import sys
from collections import Counter
from pathlib import Path

from compare_coders import kappa, parts

DATA = Path(__file__).resolve().parent / "data"
TEXTS = [("Torah", "Judaism"), ("New Testament", "Christianity"), ("Quran", "Islam")]
GOVERNS = {"M": "men", "W": "women", "B": "both (named)", "G": "everyone"}
EFFECT = {"R": "restricts", "P": "protects", "X": "mixed", "N": "none"}


def read(path):
    with path.open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write(path, rows):
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def agreement(path, verses, codes):
    key = json.loads((DATA / "coding" / "women_coder2_key.json").read_text())
    second = dict(line.split()[:2] for line in Path(path).read_text().splitlines() if line.strip())
    assert set(second) == set(key), "every sampled verse needs exactly one second code"
    byid = {v["id"]: v for v in verses}
    rows = [{"uid": u, "id": i, "text_group": byid[i]["text_group"], "coder1": codes[i], "coder2": second[u],
             "text": byid[i]["text"]} for u, i in sorted(key.items())]
    write(DATA / "coding" / "women_agreement.csv", rows)
    both = [r for r in rows if r["coder1"] != "0" and r["coder2"] != "0"]
    print(f"second coder: {len(rows)} verses, exact match {sum(r['coder1'] == r['coder2'] for r in rows)}")
    for k, name in enumerate(["is it a rule", "whose conduct", "effect on women", "effect on men"]):
        group = rows if k == 0 else both  # later positions only exist where both coders saw a rule
        po, kp = kappa([parts(r["coder1"])[k] for r in group], [parts(r["coder2"])[k] for r in group])
        print(f"  {name:<16} n={len(group)}  agreement {po:.0%}  kappa {kp:.2f}")


def main():
    verses = read(DATA / "coding" / "women_verses.csv")
    codes = {r["id"]: r["code"] for r in read(DATA / "coding" / "women_codes.csv")}
    assert {v["id"] for v in verses} == set(codes), "every listed verse needs exactly one code"
    rules = [dict(v, code=codes[v["id"]], governs=GOVERNS[codes[v["id"]][1]],
                  effect_on_women=EFFECT[codes[v["id"]][2]], effect_on_men=EFFECT[codes[v["id"]][3]])
             for v in verses if codes[v["id"]] != "0"]
    write(DATA / "women_rules.csv", rules)

    summary = []
    for text, religion in TEXTS:
        g = [r for r in rules if r["text_group"] == text]
        about = [r for r in g if r["effect_on_women"] != "none"]
        eff, gov = Counter(r["effect_on_women"] for r in about), Counter(r["governs"] for r in about)
        summary.append({"label": text, "religion": religion,
                        "verses_read": sum(v["text_group"] == text for v in verses), "rules": len(g),
                        "affect_women": len(about), "restrict_women": eff["restricts"],
                        "protect_women": eff["protects"], "mixed_women": eff["mixed"],
                        "to_women": gov["women"], "to_men": gov["men"], "to_both": gov["both (named)"],
                        "to_everyone": gov["everyone"]})
    write(DATA / "chart_summary.csv", summary)
    for s in summary:
        print(s)
    if len(sys.argv) > 1:
        agreement(sys.argv[1], verses, codes)


if __name__ == "__main__":
    main()
