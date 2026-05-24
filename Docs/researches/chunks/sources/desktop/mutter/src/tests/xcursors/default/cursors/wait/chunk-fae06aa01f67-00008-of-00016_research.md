## CHUNK Notes — `sources/desktop/mutter/src/tests/xcursors/default/cursors/wait`

- **Type/Purpose:** This chunk is binary cursor image data (not source code), likely part of the `wait` (busy/spinner) X cursor asset used by Mutter’s test cursor theme fixtures.
- **What is visible:** Repeated numeric/byte gradients and repeated blocks suggest multiple raster frames and/or multiple size variants for the same cursor.
- **Important symbols/configuration (inferred from bytes):** No code symbols are present. The recurring header-like sequences include values that look like cursor metadata (for example possible width/height values like `0x40` and `0x60`, plus hotspot/delay-like fields), but this cannot be confirmed from this chunk alone.
- **Dependencies:** Loaded by Xcursor/cursor-theme handling paths during tests; depends on binary cursor parsing support rather than compiler/toolchain code paths.
- **Integration role:** Acts as a fixture asset in `src/tests/xcursors/default/cursors/`, providing deterministic visual/input data for cursor-related behavior and regression tests.
- **Risks:**
  - Binary fixtures are opaque in code review and easy to corrupt accidentally.
  - Small byte changes can break parsing or change visual output with little textual diff signal.
  - If metadata fields (size/hotspot/delay) are malformed, tests may fail in non-obvious ways.
- **Study notes:**
  - Treat as generated/binary artifact; avoid manual editing.
  - For deeper inspection, use binary-aware tools (`file`, `xxd`, Xcursor utilities such as `xcursorgen`/cursor extractors) and compare rendered frames rather than raw bytes.
  - Validate both parseability and rendered hotspot/alignment when updating this asset.
