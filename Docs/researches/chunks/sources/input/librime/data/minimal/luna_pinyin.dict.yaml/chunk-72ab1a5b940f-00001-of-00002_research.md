### CHUNK Notes: `sources/input/librime/data/minimal/luna_pinyin.dict.yaml` (bytes `0-262144`)
- **Purpose**
  - Rime dictionary data for `luna_pinyin` (明月拼音), mapping Han characters/phrases to pinyin readings.
  - Includes single-character readings, multi-character words/idioms, and many polyphonic disambiguation entries.

- **Important symbols / configuration**
  - YAML header:
    - `name: luna_pinyin`
    - `version: "0.12.20120711"`
    - `sort: by_weight`
    - `use_preset_vocabulary: true`
  - Entry pattern in this chunk is primarily tab-separated:
    - `词条 \t 拼音`
    - `词条 \t 拼音 \t 权重%` (e.g., polyphone probability splits like `重	chong ... / 重	zhong ...`)
  - Data contains both simplified and traditional forms, plus punctuation/symbol entries and very rare CJK characters.

- **Dependencies (as declared/implied in-file)**
  - Commented source lineage: CC-CEDICT, Android PinyinIME, Chewing, 三拼詞庫, OpenCC.
  - Runtime dependency is the Rime dictionary loader/parser that understands this `.dict.yaml` schema and weighted entries.

- **Integration role**
  - Core lexical resource for Luna Pinyin candidate generation and ranking.
  - `sort: by_weight` + per-entry weights support pronunciation/candidate priority decisions.
  - Phrase-level entries (e.g., fixed collocations) help disambiguate polyphonic characters during IME conversion.

- **Risks / caveats**
  - Version timestamp is old (`2012-07-11`), so modern vocabulary may be incomplete/outdated.
  - Very large, manually curated mapping increases risk of duplicated/conflicting entries and maintenance drift.
  - Correctness depends on strict formatting (tabs, UTF-8, valid YAML header delimiters).
  - This is only chunk `1/2`; full-file conclusions (coverage, tail metadata, final consistency) are incomplete.

- **Study notes**
  - Useful to treat this file as: metadata header + massive lexicon table.
  - Polyphony handling is explicit and frequent; phrase entries are key to context-sensitive reading.
  - For tooling/analysis, parse as TSV-like rows after `...`, but preserve optional weight column and duplicate headwords with different readings.
