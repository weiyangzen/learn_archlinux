# Research: sources/desktop/mutter/src/tests/xcursors/default/cursors/nesw-resize.cur

Source group: `group-011699-b5ca7b746907`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/mutter/src/tests/xcursors/default/cursors/nesw-resize.cur`
- **Purpose:** Binary Windows cursor (`.cur`) fixture for the `nesw-resize` shape in Mutter’s xcursor test theme.
- **Important format/config signals:** Starts with CUR header `00 00 02 00` and `image_count=5`; directory entries indicate multi-size variants (visibly 96/64/48/32/24). Hotspots appear near geometric center for each size (resize-style behavior).
- **Dependencies:** Any loader/path in tests that can parse CUR/ICO-style cursor containers and DIB/ARGB payloads.
- **Integration role:** Cross-format test asset in `src/tests/xcursors/default/cursors`, likely validating theme lookup/rendering for a standard resize cursor name.
- **Risks:** Opaque binary blob (hard to diff/review), hotspot drift between sizes, and potential platform-specific CUR decoding differences (mask/alpha handling).
- **Study notes:** Validate hotspot scaling and rendered orientation by extracting frames (e.g., `icotool`/custom parser) and comparing against same-name assets in other formats.

## FILE: `sources/desktop/mutter/src/tests/xcursors/default/cursors/no-drop`
- **Purpose:** Native Xcursor-format fixture for the `no-drop` cursor name.
- **Important format/config signals:** Begins with `Xcur` magic, header length `0x10`, version `1`, TOC count `5`; TOC entries use image chunk type (`0xfffd0002`) with nominal sizes matching 24/32/48/64/96.
- **Dependencies:** Xcursor-compatible readers (libXcursor-style format expectations: TOC + per-image chunk headers + ARGB pixels).
- **Integration role:** Canonical cursor file-name form (`no-drop`, no extension) used by Xcursor theme lookup in tests.
- **Risks:** Potential mismatch vs `.cur` counterpart (hotspot, alpha, pixel differences), and binary maintenance burden.
- **Study notes:** Compare per-size hotspot/delay fields and pixel output with `no-drop.cur`; confirm both assets produce equivalent pointer alignment.

## FILE: `sources/desktop/mutter/src/tests/xcursors/default/cursors/no-drop.cur`
- **Purpose:** Windows CUR variant of the same `no-drop` cursor for compatibility/path testing.
- **Important format/config signals:** CUR header + `5` images; directory entries show sizes 96/64/48/32/24 with left-biased hotspots (visible pattern: roughly `(11,3)`, `(7,1)`, `(5,0)`, `(3,0)`, `(2,0)`).
- **Dependencies:** CUR parser in test path; bitmap/alpha interpretation compatible with Windows-cursor encoding.
- **Integration role:** Parallel asset to `no-drop` (Xcursor), enabling cross-format fixture coverage under one logical cursor name.
- **Risks:** Divergence from `no-drop` file over time, especially hotspot and anti-aliased edge behavior; hard to audit without decode tooling.
- **Study notes:** Keep a deterministic conversion/check script (decode both formats to PNG + hotspot metadata) to catch regressions during fixture updates.

