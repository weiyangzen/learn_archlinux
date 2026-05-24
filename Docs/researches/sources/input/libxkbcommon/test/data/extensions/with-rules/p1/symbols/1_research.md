# Research: sources/input/libxkbcommon/test/data/extensions/with-rules/p1/symbols/1

Source group: `group-022761-8a21219d93c3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/input/libxkbcommon/test/data/extensions/with-rules/p1/symbols/1`

- **Purpose**
  - Minimal XKB symbols fixture defining one key mapping, used as test data for extension/rules behavior.

- **Important symbols/configuration**
  - `default xkb_symbols { ... };`: declares the default symbols section in this file.
  - `key <AC01> { [a, A] };`: maps keycode `<AC01>` (home-row key position) to lowercase `a` (level 1) and uppercase `A` (shift level).

- **Dependencies**
  - Depends on XKB symbols syntax/parser expectations in `libxkbcommon` tests.
  - Implicitly depends on external rules/keymap assembly in the surrounding test scenario (`with-rules/p1` path context).

- **Integration role**
  - Serves as a tiny, deterministic input fragment for tests that compose symbols via rules/extensions.
  - Useful as a baseline when verifying merge/override behavior against additional symbol files.

- **Risks / edge cases**
  - Very narrow coverage: only one key and one symbol pair; won’t expose broader layout interactions.
  - If tests assume more keys or modifier behavior, this fixture alone may hide integration regressions.

- **Study notes**
  - Good starting example for XKB symbol file structure.
  - Compare with sibling fixtures in the same test tree to understand how rules-driven composition alters or extends this base mapping.

