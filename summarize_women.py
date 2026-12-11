"""Summarize the full-coverage coding of every verse that mentions women.

Usage:  python3 summarize_women.py [second coder's codes.txt]
Input:  data/coding/women_verses.csv, data/coding/women_codes.csv,
        data/coding/women_coder2_key.json
        data/coding/buddhist_passages.csv, data/coding/buddhist_codes.csv,
        data/coding/hindu_passages.csv, data/coding/hindu_codes.csv
Output: data/women_rules.csv, data/buddhist_rules.csv, data/hindu_rules.csv,
        data/chart_summary.csv and, with a second coder's file,
        data/coding/women_agreement.csv plus Cohen's kappa (the Buddhist and
        Hindu samples are always compared)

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
    report(rows)


def count(label, religion, read_n, rules):
    """One row of chart_summary.csv: the rules that affect women, by effect and by whom they bind."""
    about = [r for r in rules if r["effect_on_women"] != "none"]
    eff, gov = Counter(r["effect_on_women"] for r in about), Counter(r["governs"] for r in about)
    return {"label": label, "religion": religion, "verses_read": read_n, "rules": len(rules),
            "affect_women": len(about), "restrict_women": eff["restricts"], "protect_women": eff["protects"],
            "mixed_women": eff["mixed"], "to_women": gov["women"], "to_men": gov["men"],
            "to_both": gov["both (named)"], "to_everyone": gov["everyone"]}


def buddhism():
    """Rules and teachings found in the Buddhist texts. A nuns' rule that also binds monks is coded B."""
    passages = read(DATA / "coding" / "buddhist_passages.csv")
    codes = {r["id"]: r for r in read(DATA / "coding" / "buddhist_codes.csv")}
    assert {p["id"] for p in passages} == set(codes), "every listed passage needs exactly one code"
    rules = [dict(p, form=c["form"], code=c["code"], governs=GOVERNS[c["code"][1]],
                  effect_on_women=EFFECT[c["code"][2]], effect_on_men=EFFECT[c["code"][3]])
             for p in passages for c in [codes[p["id"]]] if c["code"] != "0"]
    write(DATA / "buddhist_rules.csv", rules)
    direct = [r for r in rules if r["source"] == "Suttas" and r["form"] == "rule"]
    teach = [r for r in rules if r["form"] == "teaching" and r["effect_on_women"] != "none"]
    print("Sutta teachings that affect women:", len(teach), dict(Counter(r["effect_on_women"] for r in teach)),
          dict(Counter(r["governs"] for r in teach)))
    n = Counter(p["source"] == "Suttas" for p in passages)
    second_coder("buddhist", passages, {i: c["code"] for i, c in codes.items()})
    return [count("Buddhist Suttas", "Buddhism", n[True], direct),
            count("Buddhist monastic code", "Buddhism", n[False], [r for r in rules if r["source"] != "Suttas"])]


def hinduism():
    """Rules in the Manusmriti and the Bhagavad Gita, one row each."""
    passages = read(DATA / "coding" / "hindu_passages.csv")
    codes = {r["id"]: r["code"] for r in read(DATA / "coding" / "hindu_codes.csv")}
    assert {p["id"] for p in passages} == set(codes), "every listed passage needs exactly one code"
    rules = [dict(p, code=codes[p["id"]], governs=GOVERNS[codes[p["id"]][1]],
                  effect_on_women=EFFECT[codes[p["id"]][2]], effect_on_men=EFFECT[codes[p["id"]][3]])
             for p in passages if codes[p["id"]] != "0"]
    write(DATA / "hindu_rules.csv", rules)
    if (DATA / "coding" / "hindu_coder2_codes.txt").exists():
        second_coder("hindu", passages, codes)
    return [count(text, "Hinduism", sum(p["source"] == text for p in passages),
                  [r for r in rules if r["source"] == text]) for text in ("Manusmriti", "Bhagavad Gita")]


def second_coder(name, passages, codes):
    folder = DATA / "coding"
    key = json.loads((folder / f"{name}_coder2_key.json").read_text())
    second = dict(line.split()[:2] for line in (folder / f"{name}_coder2_codes.txt").read_text().splitlines()
                  if line.strip())
    assert set(second) == set(key)
    byid = {p["id"]: p for p in passages}
    rows = [{"uid": u, "id": i, "source": byid[i]["source"], "coder1": codes[i], "coder2": second[u],
             "text": byid[i]["text"]} for u, i in sorted(key.items())]
    write(folder / f"{name}_agreement.csv", rows)
    report(rows)


def report(rows):
    both = [r for r in rows if r["coder1"] != "0" and r["coder2"] != "0"]
    print(f"second coder: {len(rows)} passages, exact match {sum(r['coder1'] == r['coder2'] for r in rows)}")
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

    summary = [count(text, religion, sum(v["text_group"] == text for v in verses),
                     [r for r in rules if r["text_group"] == text]) for text, religion in TEXTS]
    summary += buddhism()
    summary += hinduism()
    write(DATA / "chart_summary.csv", summary)
    for s in summary:
        print(s)
    if len(sys.argv) > 1:
        agreement(sys.argv[1], verses, codes)


if __name__ == "__main__":
    main()
