# Research: sources/input/libxkbcommon/test/data/extensions/without-rules/p3/symbols/c

Source group: `group-022771-03e294243ad8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/input/libxkbcommon/test/data/extensions/without-rules/p3/symbols/c`

**Purpose**
- Minimal XKB symbols fixture defining a `default xkb_symbols` section.
- Provides a single key mapping for test scenarios under `test/data/extensions/without-rules/...`.

**Important symbols / configuration**
- `default xkb_symbols { ... }`: declares the default symbols map in this file.
- `key <AC01> { [adiaeresis, Adiaeresis] };`
- `<AC01>` is the XKB key identifier (home-row “A” position on many layouts).
- Level 1/2 symbols are `adiaeresis` and `Adiaeresis` (lower/upper variants).

**Dependencies**
- XKB parser support for `xkb_symbols` sections and `key` entries.
- Recognized keycode alias `<AC01>`.
- Known keysyms `adiaeresis` / `Adiaeresis` from XKB keysym definitions.

**Integration role**
- Acts as deterministic test input for symbol-loading/merging behavior in an extension test path (`without-rules`), likely validating that symbols can be resolved without rule-based layout selection.

**Risks / edge cases**
- Very narrow coverage: only one key and one symbol pair.
- Implicit assumptions about key name validity (`<AC01>`) and keysym availability.
- If parser behavior changes around defaults/section naming, this fixture may pass/fail in non-obvious ways due to its minimality.

**Study notes**
- Useful as a baseline fixture for parser debugging because it isolates one mapping.
- Cross-check with sibling fixtures in `p1/p2/p3` and other `symbols/*` files to understand expected merge precedence and extension resolution behavior.

