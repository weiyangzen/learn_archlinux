# Research: sources/input/libxkbcommon/test/data/extensions/without-rules-2/p2/symbols/b

Source group: `group-022767-682f1f119ff1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/input/libxkbcommon/test/data/extensions/without-rules-2/p2/symbols/b`

**Purpose**
- Minimal XKB symbols test fixture defining one symbol map named `default xkb_symbols`.
- Likely used to verify symbol loading/merging behavior in the `without-rules-2` extension test scenario.

**Important symbols / configuration**
- `default xkb_symbols { ... };`: marks this as the default symbols section for this file.
- `key <AC01> { [aacute, Aacute] };`
  - `<AC01>` is a physical key identifier (home-row key position in XKB naming).
  - Assigns level-1/level-2 keysyms to `aacute` and `Aacute`.

**Dependencies**
- Depends on XKB parser semantics (`xkb_symbols`, `key`, keycode alias like `<AC01>`, keysym names).
- No direct code dependency in this snippet; consumed by libxkbcommon test harness/data loader.

**Integration role**
- Acts as atomic input data for tests under `test/data/extensions/...`.
- Provides a predictable, tiny mapping to confirm extension path handling and symbol resolution without rules processing.

**Risks / edge cases**
- Very narrow coverage: only one key and two levels; won’t expose broader layout interactions.
- Assumes `<AC01>` and keysyms are recognized in the parser environment.
- If test expectations rely on locale/layout context, this fixture alone is insufficient.

**Study notes**
- Compare with sibling files in the same test directory to understand how this fragment is combined/overridden.
- Useful as a baseline fixture when debugging symbol include order or default section selection.

