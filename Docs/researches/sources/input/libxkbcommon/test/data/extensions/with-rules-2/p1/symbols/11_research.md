# Research: sources/input/libxkbcommon/test/data/extensions/with-rules-2/p1/symbols/11

Source group: `group-022757-8ec90a38adfe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/libxkbcommon/test/data/extensions/with-rules-2/p1/symbols/11`

### Purpose
Defines a minimal XKB symbol map used in tests: it assigns one physical key to Greek lowercase/uppercase alpha. This is likely fixture data for extension/rules resolution behavior, not a full keyboard layout.

### Important Symbols / Configuration
- `default xkb_symbols { ... };`
  - Declares the default symbols section in this file.
- `key <AC01> { [Greek_alpha, Greek_ALPHA] };`
  - Binds keycode `<AC01>` (home-row key position, commonly `A` on many layouts) to:
  - Level 1: `Greek_alpha`
  - Level 2: `Greek_ALPHA`

### Dependencies
- XKB parser/loader semantics (`xkb_symbols`, `key`, key name syntax).
- Symbol names from the XKB keysym set (`Greek_alpha`, `Greek_ALPHA`).
- Upstream test harness that loads this file within `with-rules-2/p1/...`.

### Integration Role
Acts as a test input fragment in the `libxkbcommon` test data tree. It likely participates in multi-file rules/extensions composition where symbol files are selected/merged via rules and path variants (`p1`).

### Risks / Edge Cases
- Extremely narrow coverage: only one key is defined, so behavior outside `<AC01>` is unspecified by this fixture.
- Relies on keysyms being recognized; if keysym tables or parser behavior change, this test fixture may fail indirectly.
- `default` section assumptions may differ if included/overridden in larger composed layouts.

### Study Notes
- Good fixture for validating symbol-level mapping and level ordering (lowercase vs uppercase).
- To understand full test intent, inspect sibling fixtures under `with-rules-2` and the test case that references this path.

