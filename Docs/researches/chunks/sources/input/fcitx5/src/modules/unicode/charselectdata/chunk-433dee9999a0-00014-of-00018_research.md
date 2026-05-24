### CHUNK `chunk-433dee9999a0-00014-of-00018` (`sources/input/fcitx5/src/modules/unicode/charselectdata`)

**Purpose**
- This chunk is a dense lexical payload for CJK character lookup, not normal source code.
- It appears to store per-character dictionary metadata used by Unicode character selection/search (meanings, readings, radical/group info).

**Important symbols / data patterns**
- Data is NUL-delimited (`\0`) with repeating field groups like:
  - English glosses (`"sleeve; ample flowing robes"`)
  - Romanized readings (many systems: e.g., Cantonese/Jyutping-like, Mandarin pinyin, Japanese on/kun in caps/romaji)
  - Repeated variant lines for simplified/traditional/alternate forms.
- Large contiguous sections are organized by **Kangxi radicals** (explicitly visible, e.g. radical numbers and labels like radical 149, 167, etc.).
- This chunk includes many entries under clothing/speech/metal/bird/fish/body/door/radical blocks, plus chemical-element name mappings (notably in metal-radical sections).
- Tail of the chunk includes binary-looking index/offset tables (record IDs + packed offsets), indicating structured lookup acceleration.

**Dependencies**
- Depends on a loader/parser in fcitx5 unicode module that understands this exact binary/text mixed layout.
- Encoding assumptions are critical: mixed UTF-8 text + embedded NUL + binary index region.

**Integration role**
- Likely feeds char-select search features: by definition, pronunciation, radical, and variant character metadata.
- The offset table suggests it supports fast random access rather than full linear scanning only.

**Risks**
- Very fragile to manual edits: one misplaced NUL or byte shift can corrupt downstream offsets.
- Mixed-language romanization content contains duplicates/inconsistencies; search quality may degrade if normalization is weak.
- Binary trailer/index can silently desync from content if regenerated incorrectly.

**Study notes**
- Treat this as generated data unless proven otherwise.
- To understand safely, inspect the unicode module parser first and map field order from code, then decode this file with a small extractor.
- Validate by spot-checking known visible entries (e.g., radical headers and repeated glossary lines) against parsed output to confirm alignment.
