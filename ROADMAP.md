# Roadmap

Current scope: **Christianity (Bible), Islam (Quran), Judaism (Torah).** Set on 2026-12-10.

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

### Buddhism → Suttas only
- Replace the monastic rule codes (Pātimokkha / Vinaya) with the **Suttas** (discourses), e.g. from SuttaCentral.
- To do: decide which collections (Dīgha, Majjhima, Saṃyutta, Aṅguttara Nikāya).

### Jainism (after the three above)
- The Ākārāṅga Sūtra data stays in the repo. Planned once the traditions above are added.

## When a tradition comes back into scope
1. Add or update its reader in `build_dataset.py`.
2. Hand-code the new candidate rules (`data/coding/`).
3. Add the religion to `ACTIVE` in `summarize_codes.py`.
4. Re-check coder agreement (`compare_coders.py`) on a sample that includes it.
5. Update the README tables.
