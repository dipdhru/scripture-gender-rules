# Roadmap

Current scope: **Christianity (New Testament), Islam (Quran), Judaism (Torah), Buddhism (Suttas and monastic code) and Hinduism (Manusmriti and Bhagavad Gita).** Buddhism and Hinduism were added on 2026-12-11, each book shown separately.

The other traditions are out of scope until their source text is revised. Their existing data and hand codes stay in the repo (`build_dataset.py`, `data/coding/`) but `summarize_codes.py` leaves them out of the results (`ACTIVE` list).

## Future additions

### Sikhism → Guru Granth Sahib
- Replace the Sikh Rehat Maryada (a 20th-century code of conduct) with the **Guru Granth Sahib**, the scripture itself.
- To do: find a public-domain English translation with line or shabad numbering; it is mostly devotional poetry, so expect few explicit rules.

### Hinduism → Vedas
- The Manusmriti and the Bhagavad Gita were added on 2026-12-11, each as its own entry.
- Still to do: the Vedas (e.g. the Rigveda, Griffith). They are mostly hymns, so expect few rules.
- A clean digital Manusmriti would replace the three OCR scans.

### Jainism (after the two above)
- The Ākārāṅga Sūtra data stays in the repo. Planned once the traditions above are added.

## When a tradition comes back into scope
1. List every passage that mentions women, without filtering by wording (see `list_buddhist_passages.py`).
2. Read and code all of them (`data/coding/`).
3. Check a sample with a second, separate coder.
4. Add the text to `summarize_women.py`, one row per book, not per religion.
5. Update the charts page, README, codebook and notebook.
