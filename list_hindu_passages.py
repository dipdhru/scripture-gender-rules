"""List every Hindu passage to read: verses of the Manusmriti and the
Bhagavad Gita that mention women.

Usage:  python3 list_hindu_passages.py
Output: data/coding/hindu_passages.csv

Manusmriti: Georg Bühler's translation (Sacred Books of the East 25, 1886,
public domain). No clean digital copy could be downloaded, so it is read from
three OCR scans on archive.org. The verses of the first scan are used; a verse
it lost is taken from the second scan, then the third. Taken verses are marked
in the `heading` column.

Bhagavad Gita: Annie Besant's translation (4th edition, 1922, public domain in
the US), proofread on Wikisource.

As for the other texts, no filter asks whether a verse is worded like a rule.
"""

import csv
import html
import json
import re
import time
import urllib.error
import urllib.parse

from build_dataset import MANU_SCAN, RAW, fetch, hinduism, verse_marker
from list_women_verses import WOMEN

OTHER_SCANS = [
    ("https://archive.org/download/sacredbooksoftheeastvol25_202002/Sacred-Books-Of-The-East-Vol-25_djvu.txt",
     "hinduism/sbe25_a_djvu.txt"),
    ("https://archive.org/download/dli.ernet.177592/177592-The%20Sacred%20Books%20Of%20The%20East%20Vol%20Xxv_djvu.txt",
     "hinduism/sbe25_b_djvu.txt"),
]
# Words that mark a woman in these two texts but aren't in the list for the Bible and Quran.
MORE_WOMEN = re.compile(r"\b(?:wedded|husbands?|marr(?:y|ies|ied|iage)|pregnan(?:t|cy)|menstruous|courtesans?|"
                        r"maternal|matrons?|nurse)\b", re.I)
GITA = "https://en.wikisource.org/w/api.php?action=parse&format=json&formatversion=2&prop=text&page="
GITA_PAGE = "Bhagavad-Gita (Besant 4th)/Discourse {}"


def manu():
    scans = [{(r["chapter"], r["verse"]): r["text"] for r in hinduism(*MANU_SCAN)}]
    scans += [{(r["chapter"], r["verse"]): r["text"] for r in hinduism(*s)} for s in OTHER_SCANS]
    filled = 0
    for key in sorted(set().union(*scans)):
        for i, scan in enumerate(scans):
            if key in scan:
                text = scan[key]
                if i:  # a later scan may run the next verse on; cut it off there
                    m = verse_marker(key[1] + 1).search(text, 1)
                    text = text[:m.start()].rstrip() if m else text
                    text = re.sub(r"¬\s*", "", text)  # this scan marks line-end hyphens with ¬
                    filled += 1
                break
        c, v = key
        yield {"id": f"manu:{c}.{v}", "source": "Manusmriti",
               "heading": "" if not i else f"from scan {i + 1}", "text": text}
    print(f"Manusmriti: {filled} verses taken from the other scans")


def gita_chapter(n):
    url = GITA + urllib.parse.quote(GITA_PAGE.format(n).replace(" ", "_"))
    cache = f"hinduism/gita_besant_{n}.json"
    for wait in (3, 30, 60, 120):  # Wikisource limits how fast pages can be requested
        if (RAW / cache).exists():
            break
        time.sleep(wait)
        try:
            fetch(url, cache)
        except urllib.error.HTTPError as e:
            if e.code != 429:
                raise
    page = json.loads(fetch(url, cache))["parse"]["text"]
    page = re.sub(r"<(script|style)[^>]*>.*?</\1>|<sup[^>]*>.*?</sup>", "", page, flags=re.S)
    page = re.sub(r"<br\s*/?>|</p>|</div>|</dd>", "\n", page)
    lines = html.unescape(re.sub(r"<[^>]+>", "", page)).replace("\u200b", "").splitlines()
    # Each Sanskrit verse ends with its number ("॥ ४२ ॥"); Besant's English follows it.
    # The closing line ("इति ...") ends the chapter, so the footnotes after it are dropped.
    verses, current = {}, None
    for line in (ln.strip() for ln in lines):
        if re.search(r"[\u0900-\u097F]", line):
            m = re.search(r"॥\s*([०-९]+)\s*॥", line)
            if m:
                current = int(m.group(1).translate(str.maketrans("०१२३४५६७८९", "0123456789")))
            elif line.startswith("इति"):
                current = None
        elif current and line:
            verses[current] = (verses.get(current, "") + " " + line).strip()
    return {n: re.sub(r"\[\d+\]|\s*\(\d{1,2}\)?\s*$", "", t).strip(" ;:") for n, t in verses.items()}


def gita():
    for n in range(1, 19):
        for v, text in sorted(gita_chapter(n).items()):
            yield {"id": f"gita:{n}.{v}", "source": "Bhagavad Gita", "heading": "", "text": text}


def main():
    rows = [r for r in list(manu()) + list(gita())
            if WOMEN.search(r["text"]) or MORE_WOMEN.search(r["text"])]
    path = "data/coding/hindu_passages.csv"
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    for s in ("Manusmriti", "Bhagavad Gita"):
        print(f"{s:<14}{sum(r['source'] == s for r in rows):>5} passages mention women")
    assert len({r["id"] for r in rows}) == len(rows)


if __name__ == "__main__":
    main()
