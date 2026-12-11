# Roadmap

Current scope: **Christianity (New Testament), Islam (Quran), Judaism (Torah) and Buddhism (Suttas and monastic code).** Buddhism was added on 2026-12-11, with the Suttas and the monastic code shown separately.

The other traditions are out of scope until their source text is revised. Their existing data and hand codes stay in the repo (`build_dataset.py`, `data/coding/`) but `summarize_codes.py` leaves them out of the results (`ACTIVE` list).

## Future additions

### Sikhism → Guru Granth Sahib
- Replace the Sikh Rehat Maryada (a 20th-century code of conduct) with the **Guru Granth Sahib**, the scripture itself.
- To do: find a public-domain English translation with line or shabad numbering; it is mostly devotional poetry, so expect few explicit rules.

### Hinduism → three separate texts
Hinduism has no single canonical book, so each text is reported as its own entry rather than as "Hinduism":

| Label | Text | Notes |
|---|---|---|
| `hinduism_manu` | Manusmriti | Already built and coded (Bühler 1886, OCR; footnotes and merged verses cleaned 2026-12-10) |
| `hinduism_geeta` | Bhagavad Gita | To do: pick a public-domain translation (e.g. Arnold 1885 or Telang, SBE 8) |
| `hinduism_vedas` | Vedas | To do: decide which Vedas (e.g. Rigveda, Griffith); mostly hymns, so expect few rules |

### Jainism (after the two above)
- The Ākārāṅga Sūtra data stays in the repo. Planned once the traditions above are added.

## When a tradition comes back into scope
1. List every passage that mentions women, without filtering by wording (see `list_buddhist_passages.py`).
2. Read and code all of them (`data/coding/`).
3. Check a sample with a second, separate coder.
4. Add the text to `summarize_women.py`, one row per book, not per religion.
5. Update the charts page, README, codebook and notebook.
