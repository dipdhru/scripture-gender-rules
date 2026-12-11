# Gendered rules in scripture

> **These counts are being revised (11 December 2026).** The keyword filter that chose which verses to read missed many important ones, including Ephesians 5:22, 1 Timothy 2:12, Quran 4:11 and 4:34, and Deuteronomy 24:1. Please don't rely on or quote the results here, in `explainer.ipynb` or on the charts page until this notice is gone.

How many rules does each religion's core text make that apply specifically to men or to women, and do those rules restrict or protect? This project collects one core text per religion, finds the gender-relevant rules, codes each one by hand, and checks the coding with an independent second coder.

**Current scope: the three Abrahamic scriptures (Bible, Quran, Torah).** Sikhism, Hinduism and Buddhism are being re-sourced and Jainism is paused; see [`ROADMAP.md`](ROADMAP.md). Their readers and hand codes are kept in the repo, but they are not built or counted. The in-scope list lives in [`scope.py`](scope.py).

**Start with [`explainer.ipynb`](explainer.ipynb)**, a step-by-step walkthrough with charts. [`docs/how_the_data_works.html`](docs/how_the_data_works.html) explains in plain language how the texts are collected, combined and checked. [`v1.ipynb`](v1.ipynb) holds the data-validity checks, preprocessing and feature engineering.

**See the charts online:** [dipdhru.github.io/scripture-gender-rules](https://dipdhru.github.io/scripture-gender-rules/)

## Texts

| Religion | Text | Translation | Units |
|---|---|---|---:|
| Christianity | Bible (Old + New Testament) | King James Version, 1611 | 31,102 verses |
| Islam | Quran | Pickthall, 1930 | 6,236 ayahs |
| Judaism | Torah | JPS, 1917 | 5,846 verses |

## Results

Confirmed rules that mention a gender, coded by whose conduct they govern:

| Text | Rules | Only women | Only men | Both, named | Everyone | Restricts women | Protects women |
|---|---:|---:|---:|---:|---:|---:|---:|
| Christianity · Old Testament | 263 | 23 | 86 | 13 | 141 | 49 | 35 |
| Christianity · New Testament | 60 | 6 | 6 | 5 | 43 | 9 | 11 |
| Judaism · Torah | 243 | 23 | 77 | 16 | 127 | 46 | 32 |
| Islam · Quran | 44 | 7 | 16 | 6 | 15 | 10 | 17 |

- **The Torah and the Old Testament** mostly address men, including many rules about women (whom a man may marry, how he must treat his wife).
- **The New Testament** has far fewer gendered rules, and most of them apply to everyone.
- **The Quran and the New Testament** have more rules that protect women than rules that restrict them (17 vs 10 and 11 vs 9). The New Testament difference is only two rules, so it could change with a few coding decisions.

**Reliability.** An independent second coder coded a stratified sample of rules; 95 of them come from the three in-scope texts. On those, Cohen's κ was 0.93 for "is it a rule", 0.88 for "whose conduct it governs", 0.88 for effect on women and 0.80 for effect on men. Details and the remaining judgement calls are in [`CODEBOOK.md`](CODEBOOK.md).

## How to run

Requires Python 3.10+. The pipeline scripts use only the standard library; the notebook needs pandas and matplotlib.

```bash
pip install -r requirements.txt
```

```bash
python3 build_dataset.py      # download the texts -> data/religious_texts.csv (cached in data/raw/)
```

```bash
python3 tag_rules.py          # keyword filter -> data/rules_tagged.csv
```

```bash
python3 summarize_codes.py    # merge hand codes -> data/coded_rules.csv, data/results_summary.csv
```

```bash
python3 compare_coders.py data/coding/coder2_codes.txt   # inter-coder agreement
```

```bash
jupyter notebook explainer.ipynb   # walkthrough
jupyter notebook v1.ipynb          # validity checks, preprocessing, features -> data/features.csv
```

## Files

| Path | What it is |
|---|---|
| `build_dataset.py` | Downloads and parses the in-scope texts into one CSV |
| `scope.py` | The list of religions currently in scope |
| `tag_rules.py` | Keyword-based first pass: candidate rules and the genders they mention |
| `summarize_codes.py` | Merges the hand codes and counts them per text |
| `compare_coders.py` | Agreement and Cohen's κ between the two coders |
| `CODEBOOK.md` | Every tag and code, the decision rules, measured accuracy and reliability |
| `ROADMAP.md` | Traditions planned for later and how to bring one back |
| `explainer.ipynb` | Walkthrough notebook with charts |
| `v1.ipynb` | Stage 1 data collection and validity checks, Stage 2 preprocessing, Stage 3 feature engineering (incl. gendered word counts) |
| `experiments.ipynb` | Workspace for your own experiments on the data |
| `docs/how_the_data_works.html` | Plain-language guide to collecting, combining and checking the texts |
| `data/religious_texts.csv` | All texts, one row per verse, rule or paragraph |
| `data/rules_tagged.csv` | Keyword tags for every unit |
| `data/coding/` | Hand codes (`codes_*.txt`), the coding sheet, second coder's instructions, codes and agreement table |
| `data/coded_rules.csv` | The 610 confirmed gender-relevant rules (in-scope religions) with their codes |
| `data/results_summary.csv`, `data/chart_summary.csv` | Counts per text (the second has chart labels) |
| `data/features.csv` | One row per verse with clean text, labels and features (written by `v1.ipynb`, not committed) |
| `charts/index.html` | Source of the charts page |
| `build_page.py` | Builds the public charts page, `docs/index.html`, from `charts/index.html` and `data/chart_summary.csv` |

## Limitations

- One core text per religion. The Hadith, Talmud and later legal traditions contain far more gender rules.
- Old public-domain translations; gendered English wording doesn't always match the original language.
- Only rules that mention a gender were coded. Most rules in the Bible, Torah and Quran name no gender and use "he" as the default.
- Coding involves judgement (see `CODEBOOK.md`).
- Covers only Abrahamic texts for now, so no cross-tradition comparison yet.
- The gendered-word lists in `tag_rules.py` still include terms meant for other traditions ("nun", "monk"). In the Bible and Torah "Nun" is a man's name (Joshua son of Nun). Hand coding removes these from the results, but they inflate raw word counts. Women's words include she/her while men's words leave out he/him, which is the generic default, so raw word totals are not a like-for-like comparison.

## Sources and licenses

- KJV Bible: public domain, via [thiagobodruk/bible](https://github.com/thiagobodruk/bible).
- Quran, Pickthall translation: public domain (US), via [alquran.cloud](https://alquran.cloud).
- Torah, JPS 1917: public domain, via [Sefaria](https://www.sefaria.org).
- Pātimokkha, Brahmali translation: CC0, via [SuttaCentral](https://suttacentral.net).
