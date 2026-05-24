## CHUNK `chunk-6fd0751de862-00003-of-00005` — `qunicodetables.cpp`

### Purpose
This chunk is a data-heavy core of Qt’s Unicode engine. It stores compressed Unicode metadata and exposes fast lookup helpers for:
- character properties (`Properties`)
- case conversion behavior
- grapheme/word/sentence/line break classes
- IDNA status
- East Asian width
- decomposition mappings (for normalization-like operations)

### Important Symbols / Configuration
- `qGetProp(char32_t ucs4)`: central property lookup via a multi-stage trie.
  - Special split at `0x11000` for property trie indexing.
  - Asserts `ucs4 <= QChar::LastValidCodePoint`.
- `properties`, `caseConversion`, `graphemeBreakClass`, `wordBreakClass`, `sentenceBreakClass`, `lineBreakClass`, `idnaStatus`, `eastAsianWidth`: thin wrappers over `qGetProp`.
- `specialCaseMap[]`:
  - Variable-length case-mapping expansions (e.g., ligature/locale-sensitive/special Unicode cases).
  - `MaxSpecialCaseLength = 3`.
- `uc_decomposition_trie[]` + `GET_DECOMPOSITION_INDEX(ucs4)`:
  - Two-level compressed lookup with range split at `0x3400` and `0x30000`.
  - Uses `0xffff` as sentinel/no-entry.
- `uc_decomposition_map[]`:
  - Dense encoded decomposition payload table (very large; encoding scheme appears compact and control-word based).

### Dependencies
- Qt core ABI/macros/types: `Q_DECL_CONST_FUNCTION`, `Q_ALWAYS_INLINE`, `QT_FASTCALL`, `Q_CORE_EXPORT`, `Q_ASSERT`, `QSpan`.
- Unicode-related types/enums (defined elsewhere): `Properties`, `CaseConversion`, `GraphemeBreakClass`, `WordBreakClass`, `SentenceBreakClass`, `LineBreakClass`, `IdnaStatus`, `EastAsianWidth`.
- `QChar::LastValidCodePoint`.

### Integration Role
This chunk is foundational runtime data for `QtCore` text processing. Higher-level APIs in QString/QChar/text layout/normalization/IDN handling depend on these constant-time lookups for correctness and performance.

### Risks / Maintenance Concerns
- Highly generated/compressed tables: manual edits are error-prone.
- Multiple independent tables must stay version-synchronized (property trie, case tables, decomposition trie/map).
- Macro `GET_DECOMPOSITION_INDEX` evaluates `ucs4` multiple times (safe for plain variables, risky with side-effect expressions).
- Sentinels (`0xffff`) and packed encodings are compact but opaque; decoding bugs are hard to diagnose.

### Study Notes
- Next useful step: locate `struct Properties` field layout to map those 18-int initializer columns.
- Find generator scripts for this file to understand provenance and Unicode version update flow.
- Decode `uc_decomposition_map` control values (`0x101`, `0x201`, `0x210`, etc.) by checking normalization/decomposition reader code paths.
