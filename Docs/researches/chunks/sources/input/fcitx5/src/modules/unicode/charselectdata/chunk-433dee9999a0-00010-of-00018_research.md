### `sources/input/fcitx5/src/modules/unicode/charselectdata` (chunk `433dee9999a0-00010-of-00018`)

**Purpose**
This chunk is a large lexicon payload for Unicode character lookup in Fcitx5’s Unicode/charselect module. It contains per-character glosses, variant notes, and multilingual readings/transliterations.

**Important symbols / format cues (observed)**
- NUL separators (`\0`) appear to delimit fields/records.
- Semicolon-separated gloss fragments (`;`) are common inside entries.
- Frequent normalization markers: `(same as X)`, `(ancient form of X)`, `(non-classical form)`, `(corrupted form)`, `(interchangeable X)`.
- Language/dialect tags appear inline: `(Cant.)`, `(dialect)`, occasional Japanese/Korean romanized forms.
- Entry content mixes:
  - English gloss text
  - Cantonese Jyutping-like forms
  - Mandarin Pinyin
  - Rare script/variant metadata

**Dependencies**
- Depends on a parser in the Unicode module that can safely handle binary-like text with embedded NULs.
- Depends on Unicode-capable text handling and stable encoding assumptions for CJK/extension characters.
- Likely depends on upstream dictionary/Unihan-style source generation consistency.

**Integration role**
- Serves as data backing for character explanation/search in the charselect UI.
- Enables variant-aware lookup and multilingual reading display beyond basic Unicode names.

**Risks**
- Chunk is a partial slice (starts/ends mid-entry), so parser robustness at boundaries is critical.
- Mixed separators and rich punctuation raise delimiter/escaping risks if parsing is naïve.
- Large size implies memory/performance pressure for loading/indexing.
- Data quality variance (duplicate senses, “corrupted/non-classical” labels, dialect mixing) can affect ranking and UX consistency.

**Study notes**
- Verify exact record schema in the consumer parser before modifying this file.
- Confirm whether this file is generated; if yes, edit generator/source, not raw payload.
- Test lookup behavior for variant-heavy entries and dialect-tagged entries.
- Validate UTF handling and NUL-safe I/O paths end-to-end.
