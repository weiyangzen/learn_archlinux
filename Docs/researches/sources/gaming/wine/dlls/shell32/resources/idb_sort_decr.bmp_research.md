# Research: sources/gaming/wine/dlls/shell32/resources/idb_sort_decr.bmp

Source group: `group-019449-ccb5af37c7b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/shell32/resources/folder_open.svg`
- **Purpose:** Master icon source for “open folder” in `shell32`, combining scalable vector art plus embedded fallback bitmap variants.
- **Important symbols/config:** `id` slots like `icon:16-4`, `icon:16-8`, `icon:16-32`, `icon:32-4`, `icon:32-8`, `icon:32-32`, `icon:48-4`, `icon:48-8`, `icon:48-32`, `icon:256-32`; large `<defs>` gradient set (`linearGradient*`, `radialGradient*`) reused across grouped paths (`g3392`, `g3512`, `g978`).
- **Dependencies:** SVG renderer + Wine resource/icon conversion pipeline; internal `xlink:href` references between gradients and paths; embedded base64 PNG payloads.
- **Integration role:** Acts as a sprite-style resource sheet for extracting specific size/depth icon outputs used by shell UI.
- **Risks:** ID/order changes can break automated extraction; duplicated/legacy gradients and mixed vector+raster content increase maintenance fragility.
- **Study notes:** If editing, keep slot IDs and canvas layout stable; validate generated `.ico`/bitmap outputs at 16/32/48/256 sizes.

### `sources/gaming/wine/dlls/shell32/resources/help.ico`
- **Purpose:** Compiled Windows ICO container for the “help” icon used where native `.ico` is required.
- **Important symbols/config:** Binary ICO directory with multiple image entries (observably includes common sizes like 16/32/48 and multiple bit depths, plus PNG-compressed frames).
- **Dependencies:** Windows/Wine icon loader behavior, including preference rules across size/bit-depth entries.
- **Integration role:** Runtime-ready icon asset consumed directly by components expecting `.ico` rather than SVG.
- **Risks:** Binary is hard to diff/review; accidental reorder/removal of frames can cause wrong icon choice or degraded quality on specific DPI/themes.
- **Study notes:** Use `icotool`/ImageMagick to inspect exact entry table before and after edits; treat as generated artifact from higher-level sources when possible.

### `sources/gaming/wine/dlls/shell32/resources/help.svg`
- **Purpose:** Master SVG source for the “help” symbol (blue circle + question mark), including multi-size resource slots and embedded raster fallbacks.
- **Important symbols/config:** Gradient defs (`linearGradient2431`, `linearGradient2933`, `radialGradient2207*`, `radialGradient2437*`), icon slot IDs (`icon:256-32`, `icon:48-32`, `icon:32-32`, `icon:16-*`), metadata with creator/license info.
- **Dependencies:** SVG rendering and Wine’s resource conversion tooling; internal gradient references and base64 PNG image nodes.
- **Integration role:** Authoritative editable art source feeding icon exports for different shell usage paths.
- **Risks:** Mixed embedded PNG + vector paths can drift visually between sizes; metadata/license blocks should be preserved to avoid provenance loss.
- **Study notes:** Confirm visual parity across vector-rendered and embedded small-size variants; preserve slot IDs and dimensions.

### `sources/gaming/wine/dlls/shell32/resources/idb_sort_decr.bmp`
- **Purpose:** Small bitmap resource for “sort descending” indicator.
- **Important symbols/config:** BMP header indicates ~14×14, 32bpp ARGB-style payload; minimal icon-sized image intended for UI glyph use.
- **Dependencies:** Shell32 bitmap resource loading and any code that assumes exact dimensions for sort header drawing.
- **Integration role:** Paired with ascending variant to render sort direction in list/header controls.
- **Risks:** Even 1px geometry/alpha changes can blur or misalign in classic/non-scaled UI; binary-only diffs are opaque.
- **Study notes:** Verify against `idb_sort_incr.bmp` for mirrored semantics and consistent padding/alignment.

### `sources/gaming/wine/dlls/shell32/resources/idb_sort_incr.bmp`
- **Purpose:** Small bitmap resource for “sort ascending” indicator.
- **Important symbols/config:** Same structural format as descending asset (~14×14, 32bpp BMP).
- **Dependencies:** Same rendering path and size assumptions as descending counterpart.
- **Integration role:** Directional companion glyph used in sortable column/header UI states.
- **Risks:** Pair inconsistency (stroke weight, anti-aliasing, offset) creates jarring toggles between ascending/descending.
- **Study notes:** Keep both sort bitmaps edited together; test in actual header control backgrounds (light/dark/classic themes).

### `sources/gaming/wine/dlls/shell32/resources/idb_tb_large.bmp`
- **Purpose:** Large toolbar bitmap strip/atlas for shell toolbar imagery.
- **Important symbols/config:** BMP header shows very wide strip (`width=0x0468` / 1128, `height=24`, 32bpp), consistent with multi-cell toolbar resource layout.
- **Dependencies:** Toolbar code/resource script that slices fixed-width cells by index; exact pixel grid and ordering are contract-critical.
- **Integration role:** Central raster source for large toolbar button visuals in legacy bitmap-based UI paths.
- **Risks:** Reordering or changing cell width/strip geometry breaks icon-to-command mapping; alpha/premultiply issues can surface on different compositors.
- **Study notes:** Treat as indexed atlas, not free-form image; document cell size/order before modification and validate command-to-icon mapping after rebuild.

