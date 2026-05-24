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
