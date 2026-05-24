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
