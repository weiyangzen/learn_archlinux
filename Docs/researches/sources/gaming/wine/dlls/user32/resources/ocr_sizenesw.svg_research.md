# Research: sources/gaming/wine/dlls/user32/resources/ocr_sizenesw.svg

Source group: `group-019549-ac99b6e71bd5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/user32/resources/ocr_sizeall.cur`
- **Purpose:** Compiled Windows cursor (`.cur`) for the 4-way “move/size-all” pointer.
- **Important symbols/configuration:** Binary `ICONDIR` cursor container (`type=2`) with **9 image entries** (more variants than the other resize cursors); includes multiple sizes (64/48/32) and fallback encodings.
- **Dependencies:** Consumed by Win32 cursor-loading/resource code; paired source artwork is `ocr_sizeall.svg`.
- **Integration role:** Runtime asset used by `user32` when an app requests the all-direction resize cursor.
- **Risks:** Binary-only diffs are opaque; hotspot/size mismatches are easy to introduce and hard to review.
- **Study notes:** Validate generated hotspots against SVG (`64:19,19`, `48:14,14`, `32:10,10`).

### FILE: `sources/gaming/wine/dlls/user32/resources/ocr_sizeall.svg`
- **Purpose:** Authoring source for `ocr_sizeall.cur`.
- **Important symbols/configuration:** `hotspot:64/48/32`; atlas layout (`width=288,height=64`); vector slots `cursor:*‑32`; embedded PNG fallback slots `cursor:*‑1`; main geometry in `g9368/g5966/g5972`.
- **Dependencies:** Inkscape-style SVG + base64 PNG payloads used during cursor generation.
- **Integration role:** Human-editable master for 4-way resize cursor across three size tiers.
- **Risks:** Duplicate `id` values (`cursor:64-1`, etc. appear on both `<rect>` and `<image>`), which is invalid XML for strict tooling.
- **Study notes:** Left half is editable vector; right half is baked raster fallback.

### FILE: `sources/gaming/wine/dlls/user32/resources/ocr_sizenesw.cur`
- **Purpose:** Compiled diagonal resize cursor (NE↔SW).
- **Important symbols/configuration:** Cursor container with **6 entries** (likely 64/48/32 with paired encodings).
- **Dependencies:** Generated from `ocr_sizenesw.svg`.
- **Integration role:** Used for diagonal resize handles (north-east/south-west).
- **Risks:** Binary format hides accidental hotspot drift.
- **Study notes:** Expected hotspots from SVG: `64:14,14`, `48:10,10`, `32:7,7`.

### FILE: `sources/gaming/wine/dlls/user32/resources/ocr_sizenesw.svg`
- **Purpose:** Source artwork for NE↔SW resize cursor.
- **Important symbols/configuration:** `hotspot:*` markers; transformed arrow groups (`g8906/g6698/g6704`) using ±45° matrix rotation; embedded `cursor:*‑1` PNG fallbacks.
- **Dependencies:** Inkscape metadata + base64 PNG.
- **Integration role:** Defines scalable geometry for diagonal resize icon variants.
- **Risks:** Heavy transform math is easy to break when manually editing.
- **Study notes:** Same base arrow reused at three scales by matrix transforms.

### FILE: `sources/gaming/wine/dlls/user32/resources/ocr_sizens.cur`
- **Purpose:** Compiled vertical resize cursor (N↔S).
- **Important symbols/configuration:** `.cur` container with **6 entries**; includes multi-size variants.
- **Dependencies:** Built from `ocr_sizens.svg`.
- **Integration role:** Used when resizing top/bottom edges.
- **Risks:** Hotspot errors immediately affect UX precision.
- **Study notes:** Hotspots correspond to vertical axis center line (`64:12,18`, `48:9,14`, `32:6,9`).

### FILE: `sources/gaming/wine/dlls/user32/resources/ocr_sizens.svg`
- **Purpose:** Editable source for vertical resize cursor.
- **Important symbols/configuration:** `hotspot:*`; groups (`g8894/g6007/g6013`) rotate the same bidirectional arrow to vertical orientation (matrix with swapped axes).
- **Dependencies:** Inkscape-authored SVG with embedded PNG fallbacks.
- **Integration role:** Canonical design for N↔S cursor across 64/48/32.
- **Risks:** Rotation via matrix can desync visual center vs hotspot if edited naively.
- **Study notes:** Compare with `sizewe` to confirm orientation is pure rotation, not redraw.

### FILE: `sources/gaming/wine/dlls/user32/resources/ocr_sizenwse.cur`
- **Purpose:** Compiled diagonal resize cursor (NW↔SE).
- **Important symbols/configuration:** `.cur` container with **6 entries**, multi-size.
- **Dependencies:** Derived from `ocr_sizenwse.svg`.
- **Integration role:** Used for opposite diagonal resize handles.
- **Risks:** Easy to accidentally swap with `sizenesw` assets if naming is mishandled.
- **Study notes:** Hotspots mirror the other diagonal family (`14,14` / `10,10` / `7,7`).

### FILE: `sources/gaming/wine/dlls/user32/resources/ocr_sizenwse.svg`
- **Purpose:** Source artwork for NW↔SE resize cursor.
- **Important symbols/configuration:** Hotspot markers + three transformed groups (`g8900/g6649/g6655`) with opposite diagonal matrix sign from `sizenesw`.
- **Dependencies:** Inkscape SVG + base64 PNG fallback images.
- **Integration role:** Master asset for this diagonal orientation.
- **Risks:** Matrix sign mistakes can invert direction and create wrong cursor family.
- **Study notes:** Best validated by visual diff against `sizenesw.svg` (should be mirrored diagonal).

### FILE: `sources/gaming/wine/dlls/user32/resources/ocr_sizewe.cur`
- **Purpose:** Compiled horizontal resize cursor (W↔E).
- **Important symbols/configuration:** `.cur` container with **6 entries**, multi-size.
- **Dependencies:** Built from `ocr_sizewe.svg`.
- **Integration role:** Used for left/right edge resizing.
- **Risks:** Binary review is limited; malformed embedded variants can go unnoticed.
- **Study notes:** Expected hotspots from SVG: `64:20,12`, `48:15,8`, `32:10,6`.

### FILE: `sources/gaming/wine/dlls/user32/resources/ocr_sizewe.svg`
- **Purpose:** Editable source for horizontal resize cursor.
- **Important symbols/configuration:** `hotspot:*`; base arrow in `layer1-48`, scaled down in `g6608/g6614`; embedded raster fallbacks `cursor:*‑1`.
- **Dependencies:** Inkscape + embedded PNG base64 blobs.
- **Integration role:** Canonical WE cursor source.
- **Risks:** The 32px base64 blob contains visible whitespace/newline anomalies; tolerant decoders usually handle this, strict pipelines may not.
- **Study notes:** Geometry reused from the same bidirectional arrow family as `sizens` and diagonals.

### FILE: `sources/gaming/wine/dlls/user32/resources/ocr_up.cur`
- **Purpose:** Compiled upward arrow cursor.
- **Important symbols/configuration:** `.cur` container with **6 entries**, multi-size.
- **Dependencies:** Generated from `ocr_up.svg`.
- **Integration role:** Used where an upward directional cursor is required.
- **Risks:** Top-edge hotspot (`y=0`) is sensitive; one-pixel drift is user-visible.
- **Study notes:** Verify hotspot anchoring remains at top tip across 64/48/32.

### FILE: `sources/gaming/wine/dlls/user32/resources/ocr_up.svg`
- **Purpose:** Source artwork for upward cursor.
- **Important symbols/configuration:** Hotspots fixed at top row (`x=13/10/6, y=0`); arrow-with-shaft geometry (`path3762`) plus shadow offset path; scaled groups for 64/48/32.
- **Dependencies:** Inkscape SVG and embedded PNG fallback images.
- **Integration role:** Master editable template feeding the final `.cur`.
- **Risks:** Any shape edit must preserve tip alignment with hotspot; otherwise click/drag targeting feels off.
- **Study notes:** Unlike resize cursors, this is a single-direction pointer with long shaft, so aliasing differences across sizes matter more.

