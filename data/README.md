# Religious texts dataset

`religious_texts.csv` contains one row per verse, rule or paragraph from the core texts of Christianity, Islam and Judaism. The Buddhist and Hindu passages are in `coding/buddhist_passages.csv` and `coding/hindu_passages.csv`. It is rebuilt by `python3 build_dataset.py` from the cached downloads in `raw/`.

## Columns

| column | meaning |
|---|---|
| `id` | unique row id, e.g. `ISL-000123` |
| `religion` | Christianity, Islam, Judaism |
| `text_name` | Bible, Quran, Torah |
| `translation` | English translator / edition |
| `section` | Old / New Testament (Bible only) |
| `book`, `chapter`, `verse` | location within the text (meaning varies, see below) |
| `text` | the English text |
| `source_url`, `license` | where it came from and its license |

## Contents

| Religion | Text | Translation | Rows | book / chapter / verse | Quality |
|---|---|---|---:|---|---|
| Christianity | Bible (OT + NT) | King James Version (1611) | 31,102 | book / chapter / verse | Clean |
| Islam | Quran | Pickthall (1930) | 6,236 | surah / surah no. / ayah | Clean |
| Judaism | Torah (Genesis–Deuteronomy) | JPS 1917 via Sefaria | 5,846 | book / chapter / verse | Clean |
|  | **Total** |  | **43,184** |  |  |

## Other files

| file | made by | what it is |
|---|---|---|
| `rules_tagged.csv` | `tag_rules.py` | keyword tags for every verse |
| `validation_sample.csv` | `tag_rules.py` | 20 verses per religion for hand-checking the tagger |
| `coded_rules.csv` | `summarize_codes.py` | first version (superseded): 610 rules; the keyword filter missed many |
| `results_summary.csv` | `summarize_codes.py` | first version's counts per text (superseded) |
| `women_rules.csv` | `summarize_women.py` | current results: every rule found in verses that mention women |
| `buddhist_rules.csv` | `summarize_women.py` | every rule and teaching found in the Buddhist passages (`form` says which) |
| `hindu_rules.csv` | `summarize_women.py` | every rule found in the Hindu passages |
| `chart_summary.csv` | `summarize_women.py` | current counts per text, used by the charts page and notebook |
| `features.csv` | `v1.ipynb` | one row per verse: `text_clean`, labels (`candidate`, `gendered_rule`, `governs`, effects) and features (`n_words`, `female_terms`, `male_terms`, `thou_ye`, `modal_shall`, `modal_must_may`, `if_case`, `position`, `tagger_rule`). About 20 MB, so not committed; re-run the notebook to rebuild it. Note that `tagger_rule`, `female_terms` and `male_terms` were used to choose the candidates, so they leak the label. |

## Known limitations

- **Row ≠ rule.** Rows are verses or paragraphs. Many contain no rule (narrative, genealogy), and some contain several. Identifying rules is the next step of the analysis.
- **Different sizes.** The Bible has five times as many verses as the Quran or Torah, and a Quran ayah is often longer than a verse, so compare shares and rates, not raw row counts.
- **Old translations.** All translations are public domain and therefore 90–140 years old, and their gendered wording reflects their era. For close reading of a rule, check a modern translation or the original language.
- **Not included:** Hadith and Talmud. Other traditions are planned in `../ROADMAP.md`; their raw downloads stay cached in `raw/`.
