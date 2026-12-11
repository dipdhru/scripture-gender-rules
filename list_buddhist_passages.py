"""List every Buddhist passage to read: Sutta paragraphs that mention women,
and the monastic rules of nuns and monks.

Usage:  python3 list_buddhist_passages.py
Output: data/coding/buddhist_passages.csv

Suttas: Digha, Majjhima, Samyutta and Anguttara Nikaya, translated by Bhikkhu
Sujato (SuttaCentral bilara-data, CC0). Monastic codes: translated by Bhikkhu
Brahmali (CC0, SuttaCentral). Everything is downloaded once into data/raw/. The Suttas repeat themselves a
great deal, so identical paragraphs, and the near-identical ones in REPEATS,
are listed once. No filter asks whether a passage is worded like a rule.
"""

import csv
import json
import re
import subprocess
from pathlib import Path

from build_dataset import fetch

ROOT = Path(__file__).resolve().parent
RAW = ROOT / "data" / "raw"
SUTTAS = RAW / "buddhism_suttas"
BILARA = "https://github.com/suttacentral/bilara-data.git"
WOMEN = re.compile(
    r"\b(?:wom[ae]n|wi(?:fe|ves)|daughters?(?:-in-law)?|maids?|maidens?|mothers?(?:-in-law)?|nuns?|laywom[ae]n|"
    r"housewi(?:fe|ves)|girls?|females?|sisters?|courtesans?|prostitutes?|brides?|widows?|queens?|ladies|lady|"
    r"she|hers?|herself|pregnant|mistress(?:es)?|princess(?:es)?|goddess(?:es)?|nymphs?)\b", re.I)
# Near-verbatim repeats of a passage that is listed elsewhere, such as dn2:45, dn16:1.4, sn37.4:1, mn41:8 and an8.49.
REPEATS = re.compile(
    r"(?:mn27:13|mn38:33|mn94:16|mn112:14|an4\.198:9|an7\.21:6|an7\.22:8|an3\.129:\d+|an8\.4[78]:\d+|an8\.50:\d+|"
    r"an4\.176:\d+|sn17\.24:\d+|an5\.201:\d+|an6\.40:\d+|an7\.59:\d+|mn114:5|an10\.176:(?:8|27)|an10\.14:(?:6|7|13|14))$")
NUMBERED = re.compile(r"^[A-Z][\w’' ]+ \d+: ")


def download_suttas():
    tmp = RAW / "bilara-data"
    RAW.mkdir(parents=True, exist_ok=True)
    subprocess.run(["git", "clone", "-q", "--depth", "1", "--filter=blob:none", "--sparse", "-b", "published",
                    BILARA, str(tmp)], check=True)
    folders = [f"/translation/en/sujato/sutta/{n}/" for n in ("dn", "mn", "sn", "an")]
    subprocess.run(["git", "-C", str(tmp), "sparse-checkout", "set", "--no-cone", *folders], check=True)
    (tmp / "translation/en/sujato/sutta").rename(SUTTAS)


def natural(s):
    return [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", str(s))]


def suttas():
    seen = set()
    for n in ("dn", "mn", "sn", "an"):
        for path in sorted((SUTTAS / n).rglob("*.json"), key=natural):
            paragraphs = {}
            for key, text in json.loads(path.read_text(encoding="utf-8")).items():
                text = re.sub(r"</?[^>]+>", "", text).strip()
                ref = key.rsplit(".", 1)[0]
                if text and ":0" not in ref:  # :0 holds titles
                    paragraphs.setdefault(ref, []).append(text)
            for ref, parts in paragraphs.items():
                text = " ".join(parts)
                if WOMEN.search(text) and text not in seen and not REPEATS.match(ref):
                    seen.add(text)
                    yield {"id": ref, "source": "Suttas", "heading": "", "text": text}


def monastic(code, source, only_women):
    url = f"https://suttacentral.net/api/bilarasuttas/{code}/brahmali"
    data = json.loads(fetch(url, f"buddhism/{code}.json"))["translation_text"]
    rule = None
    for key, text in data.items():
        text = re.sub(r"</?[^>]+>", "", text).strip()
        verse = key.split(":")[1].partition(".")[2]
        chapter = key.split(":")[1].partition(".")[0]
        if verse.startswith("0"):
            if rule:
                yield from keep(rule, only_women)
            rule = ({"id": key.rsplit(".", 1)[0], "source": source, "heading": text, "text": ""}
                    if NUMBERED.match(text) else None)
            current = chapter
        elif rule and chapter == current:
            rule["text"] = (rule["text"] + " " + text).strip()
        elif rule:
            yield from keep(rule, only_women)
            rule = None
    if rule:
        yield from keep(rule, only_women)


def keep(rule, only_women):
    if not only_women or WOMEN.search(rule["heading"] + " " + rule["text"]):
        yield rule


def main():
    if not SUTTAS.exists():
        download_suttas()
    rows = list(suttas())
    rows += monastic("pli-tv-bi-pm", "Nuns' rules", only_women=False)
    rows += monastic("pli-tv-bu-pm", "Monks' rules", only_women=True)
    path = ROOT / "data" / "coding" / "buddhist_passages.csv"
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    for s in ("Suttas", "Nuns' rules", "Monks' rules"):
        print(f"{s:<13}{sum(r['source'] == s for r in rows):>6}")
    assert len({r['id'] for r in rows}) == len(rows)


if __name__ == "__main__":
    main()
