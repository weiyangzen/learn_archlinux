# Research: sources/desktop/gtk/demos/gtk-demo/icons/scalable/actions/mail-send-receive-symbolic.svg

Source group: `group-010391-cbceb4e9e7db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/demos/gtk-demo/icons/scalable/actions/document-edit-symbolic.svg`

- **Purpose**: 16x16 symbolic “edit document” action icon (pencil over document-like shape) for GTK demo/action UI.
- **Important symbols/config**:
  - Root `<svg>`: `width/height="16px"`, `viewBox="0 0 16 16"`.
  - Single `<path>` contains full geometry (outline + inner stroke detail).
  - Fill color fixed to `#2e3436` (dark gray), not `currentColor`.
- **Dependencies**: SVG renderer in GTK/icon theme pipeline; no script, filters, or external assets.
- **Integration role**: Asset in `icons/scalable/actions/`; likely loaded by icon name in demo actions and rendered at menu/toolbar scale.
- **Risks**:
  - Hardcoded fill may not adapt to theme foreground colors.
  - Single dense path is harder to tweak manually.
  - Pixel-fit at 16x16 can degrade if scaled improperly without hinting.
- **Study notes**:
  - Uses compact absolute/relative path commands and even-odd visual layering through one path.
  - Includes redundant trailing `z m 0 0` pattern typical of exported SVGs.

### `sources/desktop/gtk/demos/gtk-demo/icons/scalable/actions/mail-send-receive-symbolic.svg`

- **Purpose**: 16x16 bidirectional mail sync/send-receive icon (down arrow + up arrow).
- **Important symbols/config**:
  - Root `<svg>`: `16px` square with `viewBox="0 0 16 16"`.
  - One `<path>` encodes two arrow constructs in separate subpaths (`m 1 12 ...` and `m 6 -8 ...`).
  - Fixed fill `#2e3436`.
- **Dependencies**: Standard SVG path rendering only; no external references.
- **Integration role**: Action icon for “send/receive” semantics in GTK demo action sets.
- **Risks**:
  - Theme mismatch risk from hardcoded color.
  - Combined path reduces readability for future edits (two logical glyphs merged).
  - Small-stroke geometry may blur on non-integer scaling.
- **Study notes**:
  - Geometry encodes rounded-arrow behavior via implicit stroke-like filled shapes and symmetric control points.
  - Uses explicit path-closed forms rather than stroke properties.

### `sources/desktop/gtk/demos/gtk-demo/icons/scalable/actions/view-fullscreen-symbolic.svg`

- **Purpose**: 16x16 symbolic fullscreen/view-expand icon, showing opposite-corner expansion cues.
- **Important symbols/config**:
  - Root `<svg width="16" height="16">` with one `<g>` wrapper.
  - Group sets `fill="#474747"` and `color="#000"`.
  - Multiple `<path>` elements compose corners, diagonals, and tiny square accents.
  - Extensive inline `style` metadata (font/text/marker-related) appears editor-generated, mostly irrelevant to rendering of pure paths.
- **Dependencies**: SVG basic shapes; no external defs or runtime scripting.
- **Integration role**: Fullscreen action icon in GTK demo; multi-path construction supports clearer geometric separation than a single path.
- **Risks**:
  - Inline style bloat increases file noise and maintenance burden.
  - Hardcoded fill again limits automatic recoloring in themed contexts.
  - Mixed stylistic conventions vs other icons (different fill value and structure) may cause inconsistency.
- **Study notes**:
  - Compared to the other two files, this asset appears exported from a different toolchain (metadata-heavy, multi-path).
  - Candidate for normalization/minification if repository enforces consistent symbolic icon conventions.

