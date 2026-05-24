## `sources/input/fcitx5/src/modules/unicode/charselectdata` — Chunk `chunk-433dee9999a0-00012-of-00018`

### Purpose
This chunk is dictionary-style lexical data, not executable code. It appears to power Unicode character lookup/description in Fcitx5’s Unicode/charselect module by storing multilingual readings and glosses for CJK characters.

### Important Symbols / Data Shape
- Records are NUL-delimited (`\0`), with many short fields per entry.
- Fields visibly include mixed romanization and gloss layers:
  - Cantonese-style tone-number forms (e.g., `zong1`, `jyut6`).
  - Mandarin pinyin (with tone marks and numeric styles).
  - Uppercase romanized Japanese/Kan-on style readings.
  - English glosses/definitions and many place-name notes.
- The chunk is a mid-file slice (starts/ends inside records), so boundaries are incomplete here.
- Content is highly heterogeneous: lexical meanings, radical-style notes, classifier notes, archaic forms, and proper nouns.

### Dependencies / Integration Role
- Likely consumed by parser/lookup code in `fcitx5/src/modules/unicode` for:
  - Character info panels.
  - Search by reading/meaning.
  - Candidate filtering/ranking.
- Strong dependency on exact byte format (especially NUL separators and UTF-8 correctness).

### Risks
- Format fragility: any dropped/extra `\0` breaks field alignment.
- Encoding risk: mixed scripts + diacritics + large corpus can corrupt during tooling/normalization.
- Data quality drift: duplicates, variant spellings, inconsistent transliteration schemes.
- Chunk-level processing risk: this file cannot be safely edited/analyzed with line-based assumptions alone.
- Potential provenance/licensing considerations for large lexical datasets.

### Study Notes
- Next step is to confirm full record schema from chunk start/end (or parser source) before transformations.
- Use binary-safe tools (`xxd`, `strings -0`, custom parser) rather than text editors.
- Validate with structural checks:
  - Count fields per record distribution.
  - Detect malformed UTF-8.
  - Detect orphan/truncated records at chunk joins.

