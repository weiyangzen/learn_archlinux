### CHUNK Research Notes — `sources/input/librime/data/minimal/cangjie5.dict.yaml` (bytes `262144–524288`)

**Purpose (in this chunk)**
- This is dictionary payload data: mappings from Han characters to Cangjie 5 input codes.
- The visible content is almost entirely lexical entries, not YAML metadata/config.

**Observed structure**
- Dominant format is `character<TAB>code`, e.g. `䱿	nfjjl`, `㢟	nkylm`, `𣊫	aaaa`.
- Codes are lowercase alphabetic Cangjie sequences (mostly 1–5 chars).
- Includes BMP and non-BMP ideographs (many rare CJK Extension chars like `𣊫`).
- Duplicates/multi-maps are present:
  - Same character with multiple codes (e.g. `㢟	nkylm` and `㢟	nkyv`).
  - Same code for multiple characters (normal for IME candidate sets).
- First visible line begins with replacement character `�	nfivl`, indicating chunk boundary/encoding split or upstream data corruption at this byte window.

**Dependencies**
- Consumed by Rime/Librime dictionary loader (`.dict.yaml` parser + Cangjie translator pipeline).
- Depends on valid UTF-8 and stable delimiter formatting (tabs/newlines).
- Depends on header/config sections elsewhere in file (not visible in this chunk).

**Integration role**
- Provides candidate lookup table for the “minimal cangjie5” dictionary.
- Works with schema/prism/user dictionaries to produce candidate lists at typing time.

**Risks**
- Encoding integrity risk (notably the leading `�` line in this chunk).
- Formatting risk: replacing tabs with spaces or accidental line-wrap breaks entry parsing.
- Duplicate/ambiguous mappings can affect candidate ordering/UX if sort/weight metadata is inconsistent elsewhere.
- Rare-character-heavy payload may increase memory/indexing cost.

**Study notes**
- For full validation, inspect beginning of file for YAML keys (`name`, `version`, sort/candidate settings, etc.).
- Run UTF-8 validation and dedupe checks on full file, especially around chunk boundaries.
- If troubleshooting candidate quality, audit repeated code clusters and multi-code entries for the same character.
