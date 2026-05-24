# Research: sources/desktop/mutter/src/tests/xcursors/default/cursors/all-scroll.cur

Source group: `group-011689-f9d72c7927b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/mutter/src/tests/xcursors/default/cursors/all-scroll.cur`
- **Purpose:** Windows `.cur` fixture for the `all-scroll` cursor in Mutter’s test cursor theme.
- **Important symbols/config:** CUR header shows `type=2` (cursor), `count=5` images. Image set is `24,32,48,64,96` with hotspots:
  - `24x24 -> (10,10)`
  - `32x32 -> (14,14)`
  - `48x48 -> (22,21)`
  - `64x64 -> (29,29)`
  - `96x96 -> (44,43)`
- **Dependencies:** Consumed via installed `xcursors` test data (`tests/meson.build` installs `xcursors/`), and discovered through `XCURSOR_PATH` set in `meta-context-test.c`.
- **Integration role:** Alternate-format asset alongside extensionless `all-scroll` (Xcursor format), likely for format-compat coverage in cursor loading paths.
- **Risks:** Hotspot is slightly asymmetric at larger sizes (`96: 44,43`), so accidental edits can cause off-by-one pointer feel/regressions.
- **Study notes:** Same byte-size ladder as other `.cur` fixtures in this directory (`39208/17448/9928/4392/2512`), suggesting standardized generation pipeline.

### `sources/desktop/mutter/src/tests/xcursors/default/cursors/cell`
- **Purpose:** Primary Xcursor-format fixture (`Xcur` magic) for cursor name `cell`.
- **Important symbols/config:**
  - Header: `magic='Xcur'`, `header=16`, `version=0x10000`, `ntoc=5`.
  - TOC entries: five image chunks (`type=0xfffd0002`) for nominal sizes `24,32,48,64,96`.
  - Chunk headers (at parsed offsets) indicate:
    - dimensions match nominal size,
    - hotspots: `(11,11)`, `(15,15)`, `(22,22)`, `(29,29)`, `(43,43)`,
    - delay `50` (animation field present though this cursor is effectively static).
- **Dependencies:** Loaded by Wayland test clients through `wl_cursor_theme_load(...)` + `wl_cursor_theme_get_cursor(cursor_name)` (`cursor-tests-client.c`), with theme lookup driven by `XCURSOR_PATH`.
- **Integration role:** Canonical cursor-theme file for Linux/Xcursor lookup (`cell` name without extension).
- **Risks:** If hotspot or size chunk metadata drifts from visual content, scale/crop/transform cursor tests may fail subtly.
- **Study notes:** File size is `69120`, smaller than `.cur` counterpart (`73574`), confirming dual-format storage of same logical cursor.

### `sources/desktop/mutter/src/tests/xcursors/default/cursors/cell.cur`
- **Purpose:** Windows `.cur` variant of the same logical `cell` cursor fixture.
- **Important symbols/config:** CUR header `type=2`, `count=5`, sizes `24/32/48/64/96`, hotspots:
  - `24x24 -> (10,10)`
  - `32x32 -> (14,14)`
  - `48x48 -> (21,21)`
  - `64x64 -> (28,28)`
  - `96x96 -> (42,42)`
- **Dependencies:** Same test-data install and `XCURSOR_PATH` plumbing as above; co-located with extensionless `cell` file.
- **Integration role:** Cross-format fixture paired with `cell` Xcursor file; supports loader behavior validation across cursor file types.
- **Risks:** Hotspots here are consistently 1 px lower than `cell` (Xcursor) at each size, so mixing formats in tests can expose pointer-position deltas.
- **Study notes:** `.cur` and extensionless `cell` share identical size tiers and matching directory structure conventions used across the entire test theme.

