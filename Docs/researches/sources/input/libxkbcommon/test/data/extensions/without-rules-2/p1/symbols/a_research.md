# Research: sources/input/libxkbcommon/test/data/extensions/without-rules-2/p1/symbols/a

Source group: `group-022765-bc267e9e38dc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/input/libxkbcommon/test/data/extensions/without-rules-2/p1/symbols/a`

**Purpose**
- Defines a minimal XKB symbols map used as test data.
- Provides a `default xkb_symbols` section that assigns one physical key to Greek symbols.

**Important symbols / configuration**
- `default xkb_symbols { ... }`: marks this symbol map as the default variant in this file.
- `key <AC01> { [Greek_alpha, Greek_ALPHA] };`
  - `<AC01>` is the keycode position being mapped.
  - Two-level symbol list: lowercase `Greek_alpha` on level 1, uppercase `Greek_ALPHA` on level 2 (typically with Shift).

**Dependencies**
- Relies on XKB parser/loader behavior in `libxkbcommon` tests.
- Uses standard XKB symbol names (`Greek_alpha`, `Greek_ALPHA`) that must be recognized by the symbol name tables.

**Integration role**
- Part of test fixture hierarchy under `test/data/extensions/without-rules-2/...`.
- Likely consumed by tests validating symbol resolution/loading when no `rules`-based model/layout selection is present.

**Risks / edge cases**
- Very sparse mapping (single key) means tests using it must not assume full layout coverage.
- If symbol name canonicalization changes, this fixture can fail parsing or matching expectations.
- Path-sensitive test harnesses may depend on exact directory/file naming.

**Study notes**
- Useful as a canonical minimal example of `xkb_symbols` syntax.
- Good fixture to isolate parser behavior from complex include chains or multi-key layouts.

