# Research: sources/desktop/mutter/src/tests/xcursors/default/cursors/context-menu.cur

Source group: `group-011691-38d25de65c33`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/mutter/src/tests/xcursors/default/cursors/context-menu.cur`
- **Purpose:** Windows cursor-format (`.cur`) test asset for the `context-menu` cursor name inside Mutter’s test cursor theme.
- **Format / key config:** `file` reports `MS Windows cursor resource - 5 icons, 96x96, hotspot @11x3`.
- **Important binary header fields (from first directory entries):**
  - Cursor header: `type=2`, `count=5`.
  - Image sizes present: `96, 64, 48, 32, 24` px.
  - Hotspots by entry: `(11,3)`, `(7,1)`, `(5,0)`, `(3,0)`, `(2,0)`.
  - Resource lengths/offsets are embedded (e.g. first image `0x9928` bytes at `0x56`), so file-internal offsets are integrity-critical.
- **Dependencies:** Consumed through Xcursor theme lookup during tests; test setup sets `XCURSOR_PATH` to the test `xcursors` tree in `src/tests/meta-context-test.c` (`ensure_xcursor_path()`).
- **Integration role:** Provides legacy cursor-theme payload parallel to Xcursor-format files in the same directory (`name` + `name.cur` pattern).
- **Risks:** Binary blob is hard to review/diff; any byte-level edit can corrupt directory offsets/hotspots and silently break cursor loading behavior in compatibility paths.
- **Study notes:** Size is `73,574` bytes; not identical to `copy.cur` (different SHA-256), so this is not a trivial duplicate.

### `sources/desktop/mutter/src/tests/xcursors/default/cursors/copy`
- **Purpose:** Primary Xcursor-format test asset for the `copy` cursor name.
- **Format / key symbols:**
  - Magic: `Xcur` (`0x58637572`).
  - Header: `0x10` bytes, version `0x00010000`, TOC count `5`.
  - TOC type for all entries: `0xfffd0002` (matches Mutter’s `XCURSOR_IMAGE_TYPE` in `src/third_party/xcursor/xcursor.c`).
  - TOC subtypes (size selectors): `24, 32, 48, 64, 96`.
  - TOC positions: `0x4c, 0x970, 0x1994, 0x3db8, 0x7ddc`.
- **Image chunk config (per size):**
  - Chunk header length `0x24`, version `1`.
  - Width/height match subtype.
  - Hotspots: `24:(3,1)`, `32:(4,1)`, `48:(6,1)`, `64:(8,2)`, `96:(12,4)`.
  - Delay field is `0x32` for entries (even though this file is static in practice).
- **Dependencies:** Parsed by Mutter’s bundled Xcursor loader (`src/third_party/xcursor/xcursor.c`), where subtype drives best-size selection (`_XcursorFindBestSize`).
- **Integration role:** Main portable cursor payload used by theme-based cursor loading in both backend/X11 cursor paths.
- **Risks:** Any mismatch between TOC subtype/position and chunk contents will break loading; regenerating without preserving hotspots can cause pointer hit-point regressions.
- **Study notes:** Size is `69,120` bytes; this size matches many other static Xcursor files in the same test theme directory.

### `sources/desktop/mutter/src/tests/xcursors/default/cursors/copy.cur`
- **Purpose:** Windows cursor-format counterpart of `copy`, used to exercise legacy cursor-theme compatibility paths.
- **Format / key config:** `file` reports `MS Windows cursor resource - 5 icons, 96x96, hotspot @11x3`.
- **Important binary header fields:** Same entry layout pattern as `context-menu.cur` (`96/64/48/32/24` sizes with hotspot pairs `(11,3)`, `(7,1)`, `(5,0)`, `(3,0)`, `(2,0)`).
- **Dependencies:** Same test-theme resolution path (`XCURSOR_PATH` set by test harness), alongside Xcursor-format assets.
- **Integration role:** Ensures `copy` cursor name exists in `.cur` form in addition to Xcursor form, consistent with repository-wide dual-format fixture layout.
- **Risks:** Binary-only review burden; easy to introduce malformed offsets or hotspot drift during conversion/editing. Also not byte-identical to `context-menu.cur`, so accidental replacement would lose distinct test data.
- **Study notes:** Size is `73,574` bytes; SHA-256 differs from both `context-menu.cur` and `copy` (Xcursor).

