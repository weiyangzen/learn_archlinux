# Research: sources/desktop/mutter/src/tests/xcursors/default/cursors/nw-resize.cur

Source group: `group-011701-c4d13a56fb4a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/mutter/src/tests/xcursors/default/cursors/ns-resize.cur`

- **Purpose**
  - Windows cursor (`.cur`) asset for the `ns-resize` shape in Mutter’s test cursor theme corpus (`src/tests/xcursors/default/cursors`).

- **Important symbols / configuration (from binary header)**
  - CUR directory header: `reserved=0`, `type=2 (cursor)`, `count=5`.
  - 5 embedded sizes: `96, 64, 48, 32, 24`.
  - Hotspots by size: `96:(45,48)`, `64:(30,32)`, `48:(22,24)`, `32:(14,16)`, `24:(11,12)`.
  - File size: `73574` bytes.
  - Each image block begins with a `BITMAPINFOHEADER` (`0x28`, `bpp=32`, `planes=1`) and DIB-style pixel/mask payload.

- **Dependencies**
  - Depends on consumers that understand Windows CUR format.
  - Sits beside same-name Xcursor assets in test theme tree.

- **Integration role**
  - Part of installed test data via `install_subdir('xcursors', ...)` in `src/tests/meson.build:1505`.
  - No direct `.cur` load call was found in scanned Mutter test/runtime code paths (which primarily use Xcursor via `XCURSOR_PATH`).

- **Risks**
  - Binary-only artifact: hard to review in diffs and easy to regress hotspots silently.
  - Platform divergence risk if `.cur` hotspots drift from corresponding Xcursor asset behavior.

- **Study notes**
  - If behavior mismatch appears on Windows/CUR-consuming paths, validate hotspot parity against sibling `ns-resize` Xcursor file and regenerate from one source asset.

---

### FILE: `sources/desktop/mutter/src/tests/xcursors/default/cursors/nw-resize`

- **Purpose**
  - Primary Xcursor-format file for `nw-resize`; this is the format Mutter/libXcursor/Wayland cursor loaders use.

- **Important symbols / configuration**
  - Magic/header: `"Xcur"`, header length `16`, file version `0x00010000`, TOC count `5`.
  - Chunk type is `0xfffd0002` (`XCURSOR_IMAGE_TYPE`), matching Mutter’s in-tree parser constants (`src/third_party/xcursor/xcursor.c:143-152`).
  - Nominal sizes (TOC subtypes): `24, 32, 48, 64, 96`.
  - Each chunk header length: `0x24` (36 bytes).
  - Per-size hotspots: `24:(10,10)`, `32:(13,13)`, `48:(19,19)`, `64:(25,25)`, `96:(37,37)`.
  - Delay field is `50` for each image (ms in Xcursor format).
  - File size: `69120` bytes.

- **Dependencies**
  - Parsed by Mutter’s vendored Xcursor loader (`src/third_party/xcursor/xcursor.c`), then consumed by `meta-cursor-xcursor.c`.
  - Cursor name binding: `CLUTTER_CURSOR_NW_RESIZE -> "nw-resize"` (`src/backends/meta-cursor-xcursor.c:144-145`).
  - Test env forces lookup path to `src/tests/xcursors` via `XCURSOR_PATH` (`src/tests/meta-context-test.c:87-93`).

- **Integration role**
  - Core test cursor input for Wayland/Xcursor-based cursor rendering and scale/hotspot tests.
  - Installed with test assets (`meson.build:1505`) for installed-test runs.

- **Risks**
  - Hotspot correctness is high-impact; off-by-one causes visible pointer-target mismatch in transform/scaling tests.
  - Size-selection behavior depends on nearest-subtype match in Xcursor loader; removing a size can change which frame gets picked.

- **Study notes**
  - This file is the authoritative one for Mutter’s Linux test path; if only one format is maintained, keep this one as source-of-truth and regenerate `.cur` companion.

---

### FILE: `sources/desktop/mutter/src/tests/xcursors/default/cursors/nw-resize.cur`

- **Purpose**
  - Windows CUR companion for `nw-resize`, parallel to the Xcursor `nw-resize` file.

- **Important symbols / configuration (from binary header)**
  - CUR directory header: `reserved=0`, `type=2`, `count=5`.
  - 5 sizes: `96, 64, 48, 32, 24` (same size ladder as many theme assets).
  - Hotspots by size: `96:(36,36)`, `64:(24,24)`, `48:(18,18)`, `32:(12,12)`, `24:(9,9)`.
  - File size: `73574` bytes (same length class as other `.cur` files in this theme set).

- **Dependencies**
  - Requires CUR-capable loaders; not used by Mutter’s Xcursor parser.
  - Coexists with Xcursor asset of same basename in test theme directory.

- **Integration role**
  - Supplemental cross-format test data shipped with installed tests.
  - Completes the paired `name`/`name.cur` asset strategy in `src/tests/xcursors/default/cursors`.

- **Risks**
  - Notably different hotspot coordinates from Xcursor `nw-resize` at same nominal sizes (e.g., `24: 9,9` vs `10,10`), which can produce platform-specific pointer alignment differences.
  - Opaque binary maintenance risk (no textual review).

- **Study notes**
  - For consistency-sensitive work, compare runtime click-point behavior across Xcursor vs CUR consumers and standardize hotspot generation rules.

