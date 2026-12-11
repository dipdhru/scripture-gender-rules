# Codebook: tagging rules and gender

> **Scope (2026-12-11):** results cover Christianity, Islam, Judaism and, in the section "Buddhist texts", Buddhism and Hinduism (`ROADMAP.md`). Sections below that mention other religions are kept as a record of how their codes were made; those codes stay in `data/coding/` for when the traditions return.

`tag_rules.py` reads `data/religious_texts.csv` and writes `data/rules_tagged.csv` (one row per unit) and `data/validation_sample.csv` (20 rows per in-scope religion for hand-checking). Every tag comes from a visible keyword pattern in the script. This is a **baseline**: its accuracy is measured below and isn't good enough yet to publish final numbers.

## Full coverage of verses that mention women (11 December 2026)

**This section replaces all earlier results.** The sections below describe the first version and are kept as a record.

**What was wrong.** `tag_rules.py` decided which verses were read. It kept a verse only if it was worded like a command, and that skipped rules worded any other way: "Wives, submit yourselves" (Ephesians 5:22), "I suffer not a woman to teach" (1 Timothy 2:12), "Men are in charge of women" (Quran 4:34), the inheritance shares (Quran 4:11) and the bill of divorce (Deuteronomy 24:1). In a check of 149 well-known verses, 95 had never been read. The earlier agreement scores couldn't show this, because the second coder's sample was also drawn after the filter.

**What changed**
- `list_women_verses.py` lists every verse that mentions a woman in the Torah, New Testament and Quran (1,605 verses), however it is worded. Ten verses that carry on such a rule without naming women again, such as Titus 2:5, were added by hand.
- Claude read and coded every one. Verses that had a code from the first version kept it unless a correction is listed below.
- Christianity is the New Testament only, so the Torah's laws aren't counted twice. The rest of the Old Testament isn't covered.
- The comparison of "men-only" and "women-only" rules is dropped, because rules that mention only men still haven't been read in full.
- The main measure is the rules whose effect on women is `R`, `P` or `X`.

**Fragments.** A verse that only sets the scene ("If any man take a wife, and hate her") is `0`. A law over several verses counts once for each verse that states part of it, so the Torah's long procedures (childbirth, the suspected wife, vows) add many `R` codes.

**Reliability.** A separate Claude agent coded 225 verses from `data/coding/women_coder2_instructions.md`: for each text, 45 that coder 1 had called rules and 30 that coder 1 had called `0`. All 225 pairs are in `data/coding/women_agreement.csv`.

| Code position | n | κ as first coded | κ after corrections |
|---|---:|---:|---:|
| Is it a rule? | 225 | 0.89 | 0.93 |
| Whose conduct it governs | 123 | 0.83 | 0.83 |
| Effect on women | 123 | 0.76 | 0.83 |
| Effect on men | 123 | 0.68 | 0.73 |

The "after" column flatters the coding, because the corrections came from looking at the disagreements. Quote the first column. Neither coder is a person or a scholar of these texts, and both are the same kind of AI, so they may share blind spots.

**Corrections (21 verses).** Coder 1 had broken the written instructions in two ways, and these were fixed everywhere:
- "Honour thy father and thy mother" and its parallels are general rules that mention a mother in passing: `1GPP` became `1GNN` (13 verses). The Quran's 31:14 and 46:15 single out the mother, so they became `1GPN`.
- Declarations and promises aren't rules: Quran 33:4, 33:6, 33:31 and 58:2 became `0`. Quran 58:4 and Deuteronomy 22:18 don't mention an effect on women in their own words and became `1MNR`.

**The Quran result is sensitive.** In the Quran sample, coder 1 first found 19 protecting, 15 restricting and 4 mixed rules, and coder 2 found 11, 15 and 8. Coder 2 more often called a rule mixed when it protects a woman within limits. The direction of the Quran result therefore depends on the coder. Coder 2's sample supports the direction of the New Testament result (19 restricting, 5 protecting) and, less strongly, the Torah result (16 and 11; coder 1's Torah sample was even, at 14 each).

## Buddhist texts (11 December 2026)

**Passages.** `list_buddhist_passages.py` lists 1,147 Sutta paragraphs that mention women, 304 nuns' rules and the 35 monks' rules that mention women. Identical paragraphs, and the near-identical ones in `REPEATS`, are listed once. The codes use the same four positions.

**Two forms.** The Suttas often teach by describing a person's conduct and what it leads to, so each code also has a `form`:
- `rule`: a direct command, prohibition, permission or penalty, as in the other three texts.
- `teaching`: conduct described as good or bad with a result for that person, such as rebirth in heaven or hell, praise or blame. Praised or rewarded conduct is usually `P`; punished conduct or extra duties is `R`.

Only `rule` is used in the charts. `teaching` is broader than the definition used for the other texts, so the two must not be added together in a comparison.

**Coded `0`.** Claims about what women are like or can become, whether demeaning or affirming, aren't rules. Examples are that a woman can't be a Buddha (MN 115), that women don't attend councils (AN 4.80), and that women can reach awakening (AN 8.51). Counting rules therefore misses part of what these texts say about women.

**Monastic code.** A nuns' rule that monks also have is `1BRR` (174 rules). Those were matched to the monks' code and coded as a group, not one by one. A rule only for nuns is `1WRN`, or `1WXN` if it also protects other women (130 rules). A monks' rule that limits his contact with women is `1MNR` unless it protects women from him (`P`) or takes something from them (`R`).

**Reliability.** The second coder coded 140 passages from `data/coding/buddhist_coder2_instructions.md`: 100 from the Suttas and 40 from the monastic code (none of the shared rules). Pairs are in `data/coding/buddhist_agreement.csv`.

| Code position | Suttas κ | Monastic code κ |
|---|---:|---:|
| Is it a rule or teaching? | 0.64 (n=100) | all are rules |
| Whose conduct it governs | 0.89 (n=43) | 1.00 (n=40) |
| Effect on women | 0.82 (n=43) | 0.81 (n=40) |
| Effect on men | 0.85 (n=43) | 1.00 (n=40) |

Of the 20 direct rules in the sample, coder 2 called 6 not rules, so the count of 27 is soft. The direction was the same for both: 8 restricting and 2 protecting for coder 1, 7 and 3 for coder 2.

**Correction.** Six nuns' duties towards other nuns, such as nursing a sick disciple, were first coded `P`. Duties on women count as restricting, so they became mixed (`1WXN`). The κ values above are from before this change. Disagreements about the Suttas were left as coded.

## Hindu texts (11 December 2026)

**Passages.** `list_hindu_passages.py` lists the 505 Manusmriti verses and 8 Bhagavad Gita verses that mention women. The first version of this project coded the Manusmriti from keyword-filtered candidates (`codes_*_hindu_*.txt`); those codes aren't used.

**Text.** No clean digital copy of Bühler's Manusmriti could be downloaded (sacred-texts.com blocks scripts, and Wikisource has only chapter 1). The verses come from three OCR scans on archive.org: the first scan's text, with 58 verses it lost taken from the other two. The OCR printed verse 110 as "no." and 111 as "in.", which the parser now reads. 9 verses are lost in all three. Some units still contain the start of the next verse; each is coded by its own verse only.

**Decisions.** The same four positions, with these choices for a law book:
- A verse that states a legal consequence (a fine, outcasting, hell, a penance) or tells a group what to do is a rule. Definitions, classifications of people (the mixed castes of chapter 10, the twelve kinds of sons) and descriptions of what women are like (2.213, 9.14 to 9.17) are `0`.
- Marriage rules follow the Torah codes: a man told whom he may not marry is `1MRR` when a group of women is excluded (3.8, the Shudra wife verses), and `1MNR` otherwise.
- Rules that put women under guard or dependence are `R`, even when the text calls it protection (9.2, 9.5). 9.3 ("her father protects her in childhood ... a woman is never fit for independence") is `1MXN`.
- Inheritance among sons is `1MNN`; shares given to daughters or sisters are `P`, or `X` when they are smaller (9.118, a quarter share).
- Lists of whose food a Brahmin may not eat are `1MRR` when the excluded group is women (menstruating, unchaste, without male relatives).

**Reliability.** The second coder coded 128 passages from `data/coding/hindu_coder2_instructions.md`: 120 Manusmriti verses (60 rules that affect women, 25 other rules, 35 non-rules) and all 8 Gita verses. Pairs are in `data/coding/hindu_agreement.csv`.

| Code position | n | κ |
|---|---:|---:|
| Is it a rule? | 128 | 0.88 |
| Whose conduct it governs | 82 | 0.53 |
| Effect on women | 82 | 0.72 |
| Effect on men | 82 | 0.35 |

Manu often says "he" or "one" without saying who is meant, so whose conduct a rule governs, and its effect on men, are soft. In the 82 rules both coders found, coder 1 had 30 restricting, 22 protecting and 6 mixed; coder 2 had 35, 16 and 5. The direction of the result holds; the number of protecting rules may be high. No codes were changed after the comparison.

## Unit

One verse, rule or paragraph, except the Buddhist Pātimokkha. There, each rule spans several segments under a heading (e.g. "Expulsion 3: killing a human being") and is merged into one unit. Recitation formulas are labelled `liturgy` and are never rules.

## Tags

| Tag | Values | Definition |
|---|---|---|
| `is_rule` | 0 / 1 | The unit commands, forbids, permits or penalizes a behaviour. |
| `rule_type` | prohibition / permission / obligation | Prohibition if any negative cue ("shalt not", "forbidden", "is not proper", "commits an offense"); else permission ("lawful", "no sin", "may"); else obligation. |
| `mentions_women`, `mentions_men` | 0 / 1 | An explicitly gendered word appears (woman, wife, daughter, nun, she, her… / husband, son, monk, "a man"…). **he/him/his do not count**, because they are the grammatical default for everyone in these translations. |
| `gender_focus` | women / men / both / neither | Combines the two columns above: which genders the rule is *about*. |
| `addressee_guess` | women / men / both / general | Who must comply. Uses "both" for paired phrases ("a monk or a nun", "man or woman"), otherwise the first gendered word, otherwise "general". For Buddhism it is set by the code (monks' code → men, nuns' code → women). |
| `domain` | sexuality, marriage_family, purity_body, dress_appearance, inheritance_property, legal_justice, food_drink, worship_ritual, social_hierarchy, violence_war, monastic_conduct, other | The first matching keyword group, checked in that order. |

## Two cue sets, by genre

- **Law codes** (Manusmriti, Rehat Maryada, Ākārāṅga, Pātimokkha): any modal verb counts ("shall", "should", "may", "cannot", "is proper", "penance"). Nearly every unit is normative.
- **Scripture with narrative** (Bible, Torah, Quran): only second-person or legal formulas count ("thou shalt", "ye shall", "let him", "O ye who believe", "it is lawful", clause-initial commands like "Marry not", and case law "If a man… shall"). This avoids prophecy and purpose clauses ("thine enemies shall perish", "that He may reward").

## Measured accuracy (hand-checked, 2026-11-07, round 2 on a fresh sample)

| Religion | Tagged rules that really are rules | Non-rules correctly skipped |
|---|---|---|
| Buddhism | 15/15 | 5/5 |
| Jainism | 15/15 | 5/5 |
| Sikhism | 15/15 | ~3/5 (fixed after) |
| Hinduism | 13/15 | 3/5 |
| Judaism | 8/10 | 3/4 |
| Christianity | 8/12 | 6/6 |
| Islam | 7/12 | 6/6 |
| *Rules mentioning women, all religions* | *15/24* | — |

**Main error sources**
1. **Narrative commands.** One character ordering another ("Let her glean", Laban's speech) looks like a rule. This is the biggest error for the Bible, Torah and Quran.
2. **`addressee_guess` is unreliable** for rules *about* women that are *addressed to* men ("the nakedness of thy sister… thou shalt not uncover"; "a Brahmana must not look at a woman…"). Use `gender_focus` for "rules on women"; addressee needs human or LLM coding.
3. **Prophetic "thou shalt"** ("thou shalt be broken…") still passes the strict cues.

**Sanity check:** Islamic scholarship traditionally counts about 500 legal verses (āyāt al-aḥkām) in the Quran. The tagger finds 379, so it's the right order of magnitude.

## Hand coding (2026-11-07)

All 1,789 gender-relevant units outside Buddhism were read and coded by hand (Claude, one coder). Codes are in `data/coding/codes_*.txt`, and `summarize_codes.py` merges them into `data/coded_rules.csv` and `data/results_summary.csv`.

| Position | Meaning | Values |
|---|---|---|
| 1 | Is it a rule? | `0` not a rule (narrative, prophecy, prayer, definition, a character's personal order); `1` rule |
| 2 | Whose conduct it governs | `M` men only · `W` women only · `B` both, named explicitly · `G` everyone, gender incidental |
| 3 | Effect on women | `R` restricts/burdens · `P` protects/benefits/grants a right · `X` mixed · `N` none |
| 4 | Effect on men | same values |

Decisions applied throughout:
- A rule addressed to men about women ("thou shalt not uncover the nakedness of…") governs **M**. Its effect on women is **N** unless it clearly protects or burdens them.
- A rule that applies identically to both genders ("a monk or a nun should not…") is **B** and restricts both (`1BRR`).
- Priestly rules reserved for "Aaron and his sons" govern **M**: `1MNP` where they confer the office, `1MNN` for procedures.
- Biblical laws are coded the same way in the Torah (JPS) and the Old Testament (KJV). Results for Christianity are split by Testament, because most Christian traditions don't treat the Mosaic law as binding.
- **Buddhism** is coded from structure: every Pātimokkha entry restricts its own code's owner (monks' code → `1MNR`, nuns' code → `1WRN`). A 20-rule spot-check agreed 20/20.

**Reliability, stated honestly:** a blind re-code of 100 random units matched the first pass 100%. Because both passes were made by the same coder in one session with prior decisions in context, this is **not** independent evidence of reliability. It shows only that the codes are internally consistent. Inter-coder agreement still needs a second, independent coder.

## Inter-coder reliability (2026-11-07)

An independent second coder (a separate Claude agent with no access to the first codes) coded a stratified random sample of 200 units: 30 per religion, 35 for the Bible and 15 for Buddhism. It worked only from `data/coding/coder2_instructions.md`. Its codes are in `data/coding/coder2_codes.txt`, and `compare_coders.py` writes every unit with both codes to `data/coding/agreement.csv`.

| Code position | Agreement | Cohen's κ (before fix) | κ (after fix) |
|---|---:|---:|---:|
| Is it a rule? | 98% | 0.93 | 0.93 |
| Whose conduct it governs | 90% | 0.87 | 0.87 |
| Effect on women | 86% | 0.80 | 0.82 |
| Effect on men | 85% | 0.76 | 0.79 |

κ above 0.8 is usually read as strong agreement, and 0.6–0.8 as substantial.

**On the three in-scope texts (2026-12-10).** `compare_coders.py` now compares only units from religions in scope: 95 units (35 Bible, 30 Quran, 30 Torah).

| Code position | Agreement | Cohen's κ |
|---|---:|---:|
| Is it a rule? | 97% | 0.93 |
| Whose conduct it governs | 92% | 0.88 |
| Effect on women | 92% | 0.88 |
| Effect on men | 86% | 0.80 |

Exact match per text: Bible 91%, Torah 80%, Quran 70%.

**The fix:** coder 1 had coded every Jain "a monk or a nun…" rule as a shared restriction. Permissions ("…may accept…") are shared rights (`1BPP`). Twenty Jain rules whose main clause is a permission were recoded. The "after" column is slightly flattering, because this fix was found by looking at the disagreements.

**Remaining disagreements are judgement calls, left as coded:**
- *Manusmriti's "he".* Coder 1 read rules for "him" (the student, the householder) as men-only (`M`); coder 2 read "he" as generic (`G`). Manu addresses male twice-born men throughout, so both readings are defensible. This is most of why Manusmriti has the lowest exact match (50%). Its men-only count should be read as an upper bound.
- *Ceremony steps* (Sikh weddings, Jain begging procedure): whether "the couple should bow" is neutral procedure (`N`) or a duty (`R`).
- *Mixed effects* (a captive woman's protections, levirate marriage "if she consents"): `P` against `X`.

## Manusmriti footnote cleanup and recode (2026-12-10)

The OCR parser was attaching Bühler's footnotes and running page headers to verses: 158 of 2,504 rows contained them. `build_dataset.py` now identifies footnotes by line width (verse lines run ~45–55 characters, footnote lines ~60–70) and by cross-references ("See above, VII, 134"), and removes leftover header tokens. 13 rows still match footnote-like patterns: 5 of them are Bühler's own glosses in the translation ("(i. e. Brahman)"), and about 8 contain short footnote scraps. Four "verses" were footnotes stored as verses and were removed, and one missed verse (9.209) was recovered, giving 2,501 verses. The other six texts are unchanged.

Effect on the hand coding. Units are matched by chapter:verse, because Manusmriti IDs are positional and shifted.
- **Removed: no longer gender-relevant on the clean text.** 9.187 (`1MRP`) and 8.33 (`1GNN`) had passed the filter only because of footnote words. 2.19 and 6.89 had been coded `0`. Unit 117 (2.19) was part of the 100-unit self-recode sample, which is a historical record and was not re-run.
- **Recoded:** 4.178 changed from `0` to `1MNR`. The old row held only a footnote; the recovered text includes "let him not have quarrels with … his mother, … his wife, … his daughter".
- **New units:** 5.100 is `1MNR` (men's purification after a death, as in 5.63). 9.209 is `1MNP` (the same pattern as 9.208). They are in `codes_2162_hindu_recode.txt`.
- **Unchanged:** the 8 other rows that lost more than 25% of their text (2.32, 9.64, 9.123, 9.131, 9.208, 10.5, 10.66, 11.186) only lost footnote or header text, so their codes still apply.

Manusmriti changed from 330 to 331 rules, men-only from 163 to 165, everyone from 127 to 126, and restricts-women from 75 to 74. None of the changed units are in the second coder's sample, so κ is unchanged.

## Manusmriti merged verses split (2026-12-10)

The OCR often breaks a verse number ("1 79.", "10 1.", "1 1 6."), so the parser had added that verse to the end of the one before it. `build_dataset.py` now splits a verse at a marker only if two things hold: the marker is the **next** number in sequence, and that number is missing from the data. A stray number in the text therefore cannot cause a split. Markers followed by an all-caps page header ("171. HOUSEHOLDER") are skipped. This recovered 98 verses (2,501 → 2,599, about 97% of Bühler's 2,684). No verses were lost, and the other six texts are unchanged. 87 verse numbers are still missing, because the scan dropped them entirely. Three remaining markers are page headers and one is a footnote scrap; all four are correctly left unsplit.

Effect on the hand coding, matched by chapter:verse:
- **Codes moved with their content (11 pairs).** When splitting moved a verse's gendered content into the newly separated verse, the original code moved with it: 3.5→3.6 `1MNR`, 3.115→3.116 `1MPR`, 3.129→3.130 `1GNN`, 3.273→3.274 `0`, 5.80→5.81 `1GNN`, 5.100→5.101 `1MNR`, 5.138→5.139 `1GNN`, 9.100→9.101 `1MPR`, 9.149→9.150 `1GNN`, 9.169→9.170 `1GNN`, 9.171→9.172 `0`. The earlier verses no longer pass the keyword filter. Unit 215 (5.80) is in the second coder's sample, so that unit was kept and now points to 5.81, the content both coders had coded `1GNN`. κ is unchanged.
- **New judgements:** 4.180 `1MNR` ("let him not have quarrels with … his mother, … his wife, … his daughter", the content behind the earlier 4.178 recode), 7.150 `1MRN` (as 7.149), 9.81 `1WRP` (as 9.80), 9.135 `1MNP`, 11.174 `1MNR` (as 11.173 and 11.175).
- **Removed:** 2.149 `1MNR`, 4.238 `1GNN` and 8.116 `0`. Once split, they no longer pass the filter.
- **Unchanged:** the 13 coded verses that only lost the following verse's text (for example 9.80 `1WRP`). Their codes fit their own text.

Manusmriti changed from 331 to 334 rules, women-only from 34 to 35, men-only from 165 to 168, everyone from 126 to 125, and restricts-women from 74 to 76. The new codes are in `codes_2164_hindu_split.txt`.

## Recommended next step

Hand-code, or have an LLM code with human checks, only the gender-relevant subset: rules where `gender_focus` ≠ neither, about 2,160 units. Record `is_rule`, the true addressee, and whether the rule restricts, protects or grants a right. Measure agreement between coders (Cohen's κ) on 100 shared units before trusting the numbers.
