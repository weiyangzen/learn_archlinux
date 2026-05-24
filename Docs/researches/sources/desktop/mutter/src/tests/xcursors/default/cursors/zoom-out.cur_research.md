# Research: sources/desktop/mutter/src/tests/xcursors/default/cursors/zoom-out.cur

Source group: `group-011709-c3dccbe56cc7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/mutter/src/tests/xcursors/default/cursors/zoom-out.cur`

- **Purpose**
  - Binary cursor asset used by Mutter’s `src/tests/xcursors/default` fixture set.
  - Represents the `zoom-out` cursor shape for cursor-theme/xcursor test coverage.

- **Important symbols / configuration (from file header, inferred)**
  - `.cur` container (Windows CUR-style): leading bytes match `reserved=0`, `type=2 (cursor)`, `count=5`.
  - Appears to embed **5 image entries** (multi-size cursor variants).
  - Entry metadata likely includes per-image width/height plus hotspot coordinates (CUR-specific fields), then bitmap payload offsets.

- **Dependencies**
  - Consumed by cursor-loading/parsing paths in Mutter test infrastructure (not executable by itself).
  - Depends on tooling/runtime that can read CUR/ICO-style cursor resources and convert them into testable cursor images/hotspots.

- **Integration role**
  - Acts as a **golden test resource** in the default cursor theme subtree.
  - Enables regression checks for:
    - cursor file parsing,
    - multi-resolution selection behavior,
    - hotspot correctness for `zoom-out`.

- **Risks**
  - Binary fixture is opaque in reviews; accidental corruption is hard to spot in normal diffs.
  - Hotspot or directory-entry corruption can produce subtle behavioral failures (wrong click point despite visually correct cursor).
  - If tests assume exact raster bytes, re-exporting with different tools/compression/palette may cause nondeterministic failures.

- **Study notes**
  - For deeper inspection, use binary-aware tools (`file`, `icotool -l/-x`, or a hex parser) to confirm exact dimensions/hotspots per entry.
  - Keep this file treated as immutable test data unless intentionally updating cursor fixtures and corresponding expectations.

