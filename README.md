# Gendered rules in scripture

> **Corrected on 11 December 2026.** Earlier results here came from a keyword filter that missed more than half of the rules about women, including Ephesians 5:22, Quran 4:11 and 4:34, and Deuteronomy 24:1. They have been withdrawn and replaced. Please don't quote numbers from earlier versions.

Which rules in the Torah, the New Testament and the Quran affect women? Do they restrict or protect, and who is told what to do? This project reads every verse that mentions a woman, codes the rules with AI, and checks the coding with a second, separate AI coder.

**This is a study in progress, not a comment on any religion.** It isn't a criticism of Judaism, Christianity or Islam. These three come first only because their texts are available online as clean, numbered data. Hindu, Buddhist, Jain and Sikh scriptures are planned next and will be studied with the same method.

**Current scope: the three Abrahamic scriptures (Bible, Quran, Torah).** Sikhism, Hinduism and Buddhism are being re-sourced, and Jainism follows after them; see [`ROADMAP.md`](ROADMAP.md). Their readers and hand codes are kept in the repo, but they are not built or counted. The in-scope list lives in [`scope.py`](scope.py).

**Start with [`explainer.ipynb`](explainer.ipynb)**, a step-by-step walkthrough with charts. [`docs/how_the_data_works.html`](docs/how_the_data_works.html) explains in plain language how the texts are collected, combined and checked. [`v1.ipynb`](v1.ipynb) holds the data-validity checks, preprocessing and feature engineering.

**See the charts online:** [dipdhru.github.io/scripture-gender-rules](https://dipdhru.github.io/scripture-gender-rules/)

## Texts

| Religion | Text | Translation | Units |
|---|---|---|---:|
| Christianity | Bible (Old + New Testament) | King James Version, 1611 | 31,102 verses |
| Islam | Quran | Pickthall, 1930 | 6,236 ayahs |
| Judaism | Torah | JPS, 1917 | 5,846 verses |

## Results

An AI read every verse that mentions a woman in the Torah, New Testament and Quran, and coded the rules. These are the rules that affect women:

| Text | Verses read | Rules that affect women | Restrict | Mixed | Protect |
|---|---:|---:|---:|---:|---:|
| Torah | 721 | 132 | 81 | 11 | 40 |
| New Testament | 586 | 64 | 35 | 15 | 14 |
| Quran | 308 | 73 | 25 | 9 | 39 |

- **The Torah and the New Testament** have more rules that restrict women than rules that protect them. The second coder's sample points the same way: 16 restricting and 11 protecting in the Torah, 19 and 5 in the New Testament.
- **The Quran's balance is uncertain.** The main coding finds more protecting rules, but the second coder didn't: in the sample, before corrections, the first coder found 19 protecting and 15 restricting, the second 11 and 15.
- **Many rules about women are instructions to men**, most of all in the Quran (31 of 73), such as how to treat a wife during a divorce.
- The Torah is also the first five books of the Christian Old Testament, so its laws are counted once, under Torah. The rest of the Old Testament isn't covered.

These are counts from one older English translation of each text. No religious scholar has reviewed the coding, and the numbers don't rank religions.

**Reliability.** A second AI coder, with no access to the first codes, coded 225 of these verses. Cohen's κ was 0.89 for "is it a rule", 0.83 for "whose conduct it governs", 0.76 for effect on women and 0.68 for effect on men. Details are in [`CODEBOOK.md`](CODEBOOK.md).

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
python3 list_women_verses.py  # every verse that mentions a woman -> data/coding/women_verses.csv
```

```bash
python3 summarize_women.py data/coding/women_coder2_codes.txt   # results and agreement
```

```bash
python3 build_page.py         # rebuild the charts page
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
| `list_women_verses.py` | Lists every verse that mentions a woman in the three texts |
| `summarize_women.py` | Current results, and agreement between the two coders |
| `data/coding/women_codes.csv` | One code per listed verse (`0` = not a rule) |
| `data/women_rules.csv` | The rules found, with their codes in words |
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
