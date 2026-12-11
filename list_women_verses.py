"""List every verse that mentions women in the Torah, New Testament and Quran.

Usage:  python3 list_women_verses.py
Input:  data/religious_texts.csv
Output: data/coding/women_verses.csv  (the coding sheet: every matching verse)

tag_rules.py also asked whether a verse is worded like a rule, and that
skipped key verses such as Ephesians 5:22 and Quran 4:11. This list asks only
whether a verse mentions a woman; whether it is a rule is decided by reading.
"""

import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
NT_BOOKS = {"Matthew", "Mark", "Luke", "John", "Acts", "Romans", "1 Corinthians", "2 Corinthians",
            "Galatians", "Ephesians", "Philippians", "Colossians", "1 Thessalonians", "2 Thessalonians",
            "1 Timothy", "2 Timothy", "Titus", "Philemon", "Hebrews", "James", "1 Peter", "2 Peter",
            "1 John", "2 John", "3 John", "Jude", "Revelation"}
WOMEN = re.compile(
    r"\b(?:wom[ae]n(?:kind)?|wi(?:fe|ves)|midwi(?:fe|ves)|daughters?|maids?|maidens?|maid-?servants?|"
    r"bondmaids?|bondwom[ae]n|handmaids?|handmaidens?|slave-girls?|virgins?|virginity|widows?|widowhood|"
    r"mothers?|foster-mothers?|step-daughters?|girls?|females?|sisters?|concubines?|harlots?|whores?|brides?|"
    r"spouses?|damsels?|ladies|lady|queens?|adulteress(?:es)?|idolatress(?:es)?|she|hers?|herself|"
    r"menstruation|divorced?|divorcement|suckle[ds]?|with child|nakedness)\b", re.I)

# Verses that carry on a rule about women without naming them again
# (Titus 2:5, Quran 33:33, Deuteronomy 22:18 ...), added while reading.
CONTINUES = {"ISL-003566", "ISL-005108", "ISL-005219", "CHR-028493", "CHR-029914", "CHR-030428", "CHR-030429", "CHR-026387", "JUD-005458", "JUD-005483"}


def main():
    out = []
    for r in csv.DictReader((ROOT / "data" / "religious_texts.csv").open(encoding="utf-8")):
        text = {"Judaism": "Torah", "Islam": "Quran"}.get(r["religion"])
        if r["religion"] == "Christianity" and r["book"] in NT_BOOKS:
            text = "New Testament"
        if text and (WOMEN.search(r["text"]) or r["id"] in CONTINUES):
            out.append({"id": r["id"], "text_group": text, "book": r["book"], "chapter": r["chapter"],
                        "verse": r["verse"], "text": r["text"]})
    path = ROOT / "data" / "coding" / "women_verses.csv"
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, list(out[0]))
        w.writeheader()
        w.writerows(out)
    for t in ("Torah", "New Testament", "Quran"):
        print(f"{t:<14}{sum(r['text_group'] == t for r in out):>5} verses mention women")
    print(f"-> {path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
