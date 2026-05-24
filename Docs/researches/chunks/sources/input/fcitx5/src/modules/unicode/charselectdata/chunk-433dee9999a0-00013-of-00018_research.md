## Chunk Analysis: `fcitx5/src/modules/unicode/charselectdata` (bytes 3145728–3407872)

**Purpose**
- This chunk is a **dictionary/data payload** for Unicode character lookup in Fcitx5’s Unicode/charselect flow.
- It stores per-character lexical metadata: glosses (English), multiple pronunciations/romanizations, and cross-lingual readings.

**Important Symbols / Data Shape**
- Records are separated by **NUL (`\0`) bytes**, not line-oriented plain text.
- Entries appear to carry multiple fields in sequence, commonly including:
  - Cantonese-like romanization
  - Mandarin pinyin (with tone marks)
  - Additional Sino-Xenic readings (Japanese/Korean/Vietnamese-style romanizations and uppercase forms)
  - English gloss / short definition
- The chunk covers many CJK lexical groups/radicals (e.g., water/fire/insect/plant/clothing-related sections), suggesting ordered traversal through a large lexicon.

**Dependencies**
- This file depends on a parser in the Unicode module that understands:
  - NUL-delimited tokenization
  - Expected field ordering/count (or tolerant variable-width parsing)
  - UTF-8/multibyte handling for diacritics and CJK
- Upstream lexical source consistency is critical (format, encoding, and delimiter rules).

**Integration Role**
- Acts as a **runtime lookup corpus** for character selection/search/display in the Unicode module.
- Likely feeds candidate detail panels: pronunciation variants + short meanings for selected characters.

**Risks / Quality Concerns**
- **Format fragility**: NUL-delimited structured text is easy to break with manual edits.
- **Inconsistent records**: visible duplicates, variant spellings, and occasional noisy tokens (e.g., “indecipherable”) may cause uneven UX/search hits.
- **Mixed-script/encoding complexity**: diacritics and heterogeneous transliteration systems increase normalization risk.
- **Chunk boundary risk**: this is a partial view; records may be split at boundaries, so local inspection can misread completeness.

**Study Notes**
- Confirm exact schema from the corresponding parser in `src/modules/unicode` before modifying data.
- Add/verify a validation pass: field-count sanity, UTF-8 validity, duplicate detection, and malformed-token reporting.
- If search quality matters, plan normalization rules per romanization system instead of treating all fields uniformly.
