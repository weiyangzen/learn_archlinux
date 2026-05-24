# Research: sources/input/libxkbcommon/test/data/locale/en_US.UTF-8/Compose

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/input/libxkbcommon/test/data/locale/en_US.UTF-8/Compose`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/input/libxkbcommon/test/data/locale/en_US.UTF-8/Compose/chunk-dd7e1d30b855-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/input/libxkbcommon/test/data/locale/en_US.UTF-8/Compose/chunk-dd7e1d30b855-00002-of-00003_research.md` |
| 3 | 524288-555043 | `Docs/researches/chunks/sources/input/libxkbcommon/test/data/locale/en_US.UTF-8/Compose/chunk-dd7e1d30b855-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-dd7e1d30b855-00001-of-00003`

## CHUNK: `sources/input/libxkbcommon/test/data/locale/en_US.UTF-8/Compose` (bytes 0–262144)

- **Purpose**
  - Locale-specific Compose table used as test data for `libxkbcommon` compose handling.
  - Defines how key sequences (Compose key and dead keys) map to Unicode output.

- **Important symbols/configuration**
  - Core triggers: `<Multi_key>` and many `dead_*` keysyms (`dead_acute`, `dead_caron`, `dead_horn`, etc.).
  - Rule shape: `sequence : "UTF-8 char(s)" keysym # comment`.
  - Supports multiple aliases per character (different input sequences producing same output).
  - Includes manually curated section (“Part 1”), auto-generated Hangul Jamo composition section (“Part 2”), and large multilingual extensions (“Part 3”).
  - Uses both named keysyms (`Greek_alpha`, `Cyrillic_IE`) and hex-like keysym tokens (`<U1100>`, `<U1E00>`, etc.).

- **Dependencies**
  - Depends on XKB/X11 keysym naming conventions and compose-file parser behavior.
  - Depends on UTF-8 correctness in file parsing and output handling.
  - Tied to locale test context: `en_US.UTF-8`.

- **Integration role**
  - Acts as a broad-coverage fixture for compose engine behavior: Latin diacritics, punctuation/symbols, ligatures, Hangul, Greek, Cyrillic, Arabic, Indic scripts, Tibetan, etc.
  - Exercises sequence length/ordering complexity (2+ key sequences, dead-key chaining, overlapping aliases).
  - Validates compatibility-style behavior rather than minimal ruleset behavior.

- **Risks**
  - High rule volume and duplication increase risk of precedence/ambiguity bugs.
  - Comment explicitly notes conflicts in generated Hangul sequences were left unresolved.
  - Easy to introduce regressions through manual edits (escaping, ordering, accidental duplicate overrides).
  - This is only chunk 1/3, so full-file conflict/resolution behavior cannot be concluded yet.

- **Study notes**
  - When analyzing parser behavior, focus on sequence conflict resolution order and “first match vs best match” semantics.
  - Pay special attention to dead-key + `Multi_key` mixed paths and multi-script sections where aliases are dense.
  - For verification, compare generated Hangul block assumptions with parser/tests that assert deterministic winner selection.

### Chunk 2: `chunk-dd7e1d30b855-00002-of-00003`

### CHUNK Notes: `sources/input/libxkbcommon/test/data/locale/en_US.UTF-8/Compose` (bytes 262144–524288)

- **Purpose**: This chunk is a dense middle section of Compose-sequence definitions mapping key sequences (`<dead_*>`, `<Multi_key>`, keysyms) to Unicode output strings. It serves as authoritative test input for compose parsing and symbol resolution.
- **Observed coverage**:  
  - Large **polytonic Greek** matrix (breathing marks, acute/grave/tilde, iota subscript/prosgegrammeni, upper/lower case, precomposed codepoints).  
  - **Math/logic negations and relations** using overlay patterns (often with `U0338`).  
  - **Superscript/subscript** digits/operators and circled numbers/letters.  
  - **Kana voicing/semi-voicing** (hiragana/katakana dakuten/handakuten mappings).  
  - **Hebrew presentation-form ligature-style entries** and some musical symbols.  
  - Locale/custom blocks (Khmer digraphs, Arabic Lam-Alef, Bépo/French-Dvorak additions).  
  - Start of **Cyrillic NFD-style** compositions appears at chunk end.
- **Important symbols/config patterns**:  
  - Canonical Compose syntax: `<seq...> : "glyph" Uxxxx # comment`.  
  - Heavy aliasing: multiple input sequences map to same output (e.g., dead-key path and `Multi_key` path).  
  - Uses both named keysyms (`Greek_alpha`, `kana_KA`) and raw Unicode keysyms (`U1Fxx`, `Uxxxx`).  
  - Includes combining-mark outputs (`U0300` etc.) and precomposed outputs; both are intentionally mixed.
- **Dependencies**:  
  - Relies on XKB keysym names and Unicode mapping tables recognized by libxkbcommon compose parser.  
  - Depends on compose engine behavior for multi-step dead-key chains and sequence precedence/conflict handling.
- **Integration role**:  
  - As test data under `test/data/locale/en_US.UTF-8`, this chunk likely validates parser correctness, keysyms lookup, Unicode emission, and compatibility with broad real-world compose conventions (legacy + extended locale additions).
- **Risks / fragility**:  
  - High risk of regressions from tiny edits (ordering, duplicate/near-duplicate rules, whitespace/comments).  
  - Mixed precomposed vs combining outputs can cause normalization-sensitive test differences.  
  - Alias explosion increases chance of accidental shadowing/conflicts in compose trie resolution.
- **Study notes**:  
  - Treat this as **data-driven behavior spec**, not hand-optimized content.  
  - For debugging, group failures by script block (Greek, Kana, math, etc.) and by rule form (`dead_*` chain vs `Multi_key`).  
  - Since this is chunk `2/3`, confirm sequence precedence and any include/header semantics from surrounding chunks before drawing global conclusions.

### Chunk 3: `chunk-dd7e1d30b855-00003-of-00003`

## CHUNK Notes: `sources/input/libxkbcommon/test/data/locale/en_US.UTF-8/Compose` (bytes 524288–555043)

### Purpose
This chunk is a Compose-table data segment defining key-sequence-to-Unicode mappings. It focuses on:
- Cyrillic letters combined with diacritics (mostly via combining marks).
- A large APL symbol block (Unicode APL functional symbols and related math operators).
- Compatibility aliases and ordering variants for the same output symbol.

### Important symbols/configuration
- Compose syntax pattern: `<key> <key> ... : "output" [Uxxxx/name] # comment`.
- Heavy use of dead-key paths and `Multi_key` paths for equivalent output:
  - Examples: `dead_acute`, `dead_grave`, `dead_macron`, `dead_circumflex`, `dead_doublegrave`, `dead_invertedbreve`.
- Cyrillic mappings are systematic across lower/upper letters (`a/A`, `ie/IE`, `i/I`, `o/O`, `u/U`, `er/ER`) with combining accents/macron/circumflex/etc.
- APL section maps many two-key compose pairs to symbols in roughly `U2336..U2379`, often with both key orders to model overstrike-like order independence.
- Notable explicit mapping: `<Multi_key> <backslash> <o> <slash> : "🙌"`.

### Dependencies
- Depends on XKB/Compose keysym names (`<Multi_key>`, `<U2395>`, `<Cyrillic_o>`, etc.).
- Depends on Unicode rendering of combining sequences and APL code points.
- Depends on Compose parser behavior for multi-key sequences, alternate aliases, and comment-tolerant parsing.

### Integration role
- Acts as locale test/input data for libxkbcommon Compose handling.
- Provides dense coverage for:
  - Combining-mark output correctness.
  - Non-Latin script support.
  - Extended technical symbol composition (APL/math).
  - Sequence aliasing and reversed-order acceptance.

### Risks
- Combining-mark normalization/rendering variance across consumers (NFC/NFD/display differences).
- Potential compose-sequence conflicts noted in comments (`macron`, `underscore+apostrophe`, `semicolon+underscore` clashes).
- Keyboard availability assumptions can break practical reachability of some sequences.
- Large alias sets can increase ambiguity/maintenance burden.

### Study notes
- This is a partial tail chunk; comments indicate known non-working or conflicting lines intentionally retained.
- The Cyrillic block is template-like and useful for checking parser consistency across case and accent families.
- The APL block encodes historical overstrike semantics by duplicating both key orders, a useful pattern when validating order-insensitive expectations.
