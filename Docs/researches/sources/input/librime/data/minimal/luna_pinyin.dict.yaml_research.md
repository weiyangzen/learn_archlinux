# Research: sources/input/librime/data/minimal/luna_pinyin.dict.yaml

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/input/librime/data/minimal/luna_pinyin.dict.yaml`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/input/librime/data/minimal/luna_pinyin.dict.yaml/chunk-72ab1a5b940f-00001-of-00002_research.md` |
| 2 | 262144-282450 | `Docs/researches/chunks/sources/input/librime/data/minimal/luna_pinyin.dict.yaml/chunk-72ab1a5b940f-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-72ab1a5b940f-00001-of-00002`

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

### Chunk 2: `chunk-72ab1a5b940f-00002-of-00002`

### `sources/input/librime/data/minimal/luna_pinyin.dict.yaml` (chunk `262144-282450`)
**Purpose**
- This chunk is a lexical mapping table for Rime/Luna Pinyin: Chinese graphemes and phrases mapped to pinyin readings.
- It expands coverage into high-Unicode/rare forms, variant glyphs (traditional/simplified/compatibility forms), and polyphonic characters.

**Important symbols / configuration patterns**
- Line structure is tab-separated: `词条<TAB>拼音[<TAB>权重]`.
- Pronunciation probabilities appear as percentages for polyphones (e.g., `顫 chan 90.89%`, `zhan 9.11%`).
- Multi-syllable pinyin uses spaces (e.g., `高分辨率 gao fen bian lv`).
- Includes both single characters and phrase entries (e.g., `飛行員`, `養殖業`, `驚天動地`).
- Contains legacy/compatibility ideographs and CJK extensions (including characters outside BMP).

**Dependencies**
- Consumed by Rime dictionary build/runtime pipeline (dictionary compiler + input method engine).
- Relies on UTF-8-safe parsing and stable tab-delimited tokenization.
- Practical behavior depends on schema/speller settings elsewhere (tone handling, simplification conversion, candidate ranking).

**Integration role**
- Acts as a pronunciation and candidate-source layer for pinyin input.
- Improves recall for uncommon characters, name/place variants, classical forms, and cross-script variants.
- Probabilities guide default candidate ordering for ambiguous readings.

**Risks / quality concerns**
- Frequency tags with `0%`/`100%` may be heuristic or legacy and can bias ranking hard.
- Duplicate/near-duplicate variant entries can inflate candidate noise.
- Rare compatibility code points may render inconsistently across fonts/platforms.
- Mixed traditional/simplified plus phrase-level entries can introduce normalization/conversion edge cases.

**Study notes**
- This segment clusters around semantic blocks: head/face (`页/頁`), wind, food, horse, fish, birds, deer, wheat, black, teeth, dragon/turtle, then extension ideographs.
- Good sample for testing: polyphone ranking, variant glyph lookup, rare-character input, and phrase-vs-single-character candidate competition.
