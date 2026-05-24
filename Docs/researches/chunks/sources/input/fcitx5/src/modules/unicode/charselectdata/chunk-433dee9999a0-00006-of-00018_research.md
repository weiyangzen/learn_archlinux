### `sources/input/fcitx5/src/modules/unicode/charselectdata` (chunk `433dee9999a0-00006-of-00018`)

**Purpose**
- This chunk looks like a serialized Unicode character metadata database for Fcitx5’s Unicode/character selection module.
- It combines compact binary indexing with human-readable annotation strings (names, aliases, decomposition hints, script/language notes, usage notes).

**Important symbols / configuration visible in this chunk**
- Many NUL-separated textual fields describing code points and symbols, including:
  - Control-character names (`NULL`, `START OF HEADING`, etc.).
  - Punctuation/symbol notes (`apostrophe`, `minus sign`, `angstrom`, etc.).
  - Compatibility/decomposition mappings (`0041 0300`, `<super> 0032`, `<fraction> ...`, `<circle> ...`, `<square> ...`).
  - Unicode usage guidance (`preferred character ...`, language/script-specific notes).
- Structured tags appear embedded as plain text:
  - `<super>`, `<sub>`, `<fraction>`, `<noBreak>`, `<circle>`, `<square>`, `<font>`, `<vertical>`.
- Large binary-looking index blocks before text suggest offset tables into a string pool.

**Dependencies (inferred from content)**
- Depends on Unicode normative and informative data (character names, decompositions, compatibility mappings, script usage notes).
- Likely generated from upstream Unicode data files rather than hand-maintained.

**Integration role**
- Serves as runtime lookup data for character browsing/search/details in the Unicode module.
- Likely powers:
  - character name lookup,
  - keyword/annotation search,
  - display of aliases/decomposition and language notes.

**Risks / maintenance concerns**
- Binary-ish packed format is fragile: any generator/runtime mismatch can corrupt lookups.
- Data version drift risk: if Unicode version changes but this blob is stale, search/help text becomes inconsistent.
- Large static blob implies memory/load-time impact if not memory-mapped or lazily accessed.
- English-heavy annotation text may limit localized UX unless handled elsewhere.

**Study notes**
- This chunk starts mid-file (byte range `1310720-1572864`), so schema/header definitions are not visible here.
- To fully document format, inspect:
  - file start for magic/version/layout,
  - code that loads/parses `charselectdata`,
  - build-time generator script that emits this blob.
