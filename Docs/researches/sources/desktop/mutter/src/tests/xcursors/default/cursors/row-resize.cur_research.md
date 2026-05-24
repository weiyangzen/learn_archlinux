# Research: sources/desktop/mutter/src/tests/xcursors/default/cursors/row-resize.cur

Source group: `group-011703-25e3fe63762c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/mutter/src/tests/xcursors/default/cursors/pointer.cur`
- **Purpose:** Windows `.cur` asset for the default pointer shape used by Mutter’s cursor test data set.
- **Important symbols/configuration:** Starts with CUR header (`00 00 02 00`) and **5 image entries**. Directory bytes indicate multi-size variants (96, 64, 48, 32, 24 px) with per-size hotspots near the upper-left (e.g. ~`(29,15)`, `(19,11)`, `(14,8)`, `(9,6)`, `(6,4)`).
- **Dependencies:** Parsed by CUR/ICO-compatible loaders (test tooling, conversion utilities, or platform cursor loaders), not by C source directly.
- **Integration role:** Serves as ground-truth binary fixture for validating cursor theme/resource handling in tests.
- **Risks:** Easy to corrupt via text-mode edits; hotspot drift causes click-target regressions; binary diffs are hard to review.
- **Study notes:** Inspect with binary-aware tools (`icotool`, `file`, hex dump) and verify hotspots/size table after any regeneration.

### FILE: `sources/desktop/mutter/src/tests/xcursors/default/cursors/row-resize`
- **Purpose:** Xcursor-format asset (`Xcur` magic) for the row-resize cursor in test fixtures.
- **Important symbols/configuration:** Header begins with `Xcur` and version-like `0x10`; TOC includes multiple image chunks (type `0xfffd0002`, typical Xcursor image type) for nominal sizes 24/32/48/64/96.
- **Dependencies:** Consumed by Xcursor-compatible loaders (e.g., Linux desktop stack paths used by Mutter tests).
- **Integration role:** Linux/Xcursor counterpart to `.cur` assets, ensuring size-selection/hotspot behavior is validated in native cursor format.
- **Risks:** Binary format is structured but opaque in diffs; mismatched TOC offsets or chunk corruption makes the whole cursor unreadable.
- **Study notes:** Use `xcursorgen`/Xcursor utilities to dump metadata and verify image count, nominal sizes, and hotspot consistency.

### FILE: `sources/desktop/mutter/src/tests/xcursors/default/cursors/row-resize.cur`
- **Purpose:** Windows `.cur` version of the row-resize cursor fixture.
- **Important symbols/configuration:** CUR header with **5 variants** (96/64/48/32/24). Hotspots appear centered for horizontal resize interaction (e.g. ~`(45,48)`, `(30,32)`, `(22,24)`, `(14,16)`, `(11,12)`).
- **Dependencies:** CUR parsers/loaders in tooling or cross-format conversion tests.
- **Integration role:** Enables parity checks between Xcursor (`row-resize`) and CUR (`row-resize.cur`) representations in repository test assets.
- **Risks:** Divergence from `row-resize` (Xcursor) can create platform-specific behavior differences; hotspot mismatch is the most likely functional regression.
- **Study notes:** Compare this file against `row-resize` by rendering all sizes and checking both visual shape and hotspot location.

