# Research: sources/gaming/wine/dlls/comctl32/idb_view_large.svg

Source group: `group-018524-960cb501d772`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/comctl32/idb_std_large.bmp`
- **Purpose:** Compiled bitmap strip for standard large toolbar images (`idb_std_large` / likely `IDB_STD_LARGE_COLOR`).
- **Key symbols/config:** BMP + BITMAPV4-style header (`0x6C` DIB), 32-bit BGRA with channel masks; dimensions are consistent with a **24px-tall strip** and **15 slots** (360/24).
- **Dependencies/integration:** Consumed by comctl32 toolbar image loading paths (e.g., `TB_LOADIMAGES` standard set); index order must match `STD_*` constants.
- **Risks/study notes:** Binary-only edits are opaque; any slot reordering or off-by-one shift will silently remap toolbar commands.

### FILE: `sources/gaming/wine/dlls/comctl32/idb_std_large.svg`
- **Purpose:** Editable source for the large standard strip that is rasterized into the BMP.
- **Key symbols/config:** Root id `bitmap:360-32`, `width="360" height="24"`; many `<image>` tiles (`22x22` at 24px grid offsets), plus vector overlays/gradients (`linearGradient*`, `radialGradient*`, group `g4011`).
- **Dependencies/integration:** Depends on Inkscape metadata/IDs and embedded base64 PNG payloads; serves as authoring source for generated bitmap resources.
- **Risks/study notes:** Contains substantial legacy/duplicate defs; easy to break atlas alignment if tile x/y or canvas size changes.

### FILE: `sources/gaming/wine/dlls/comctl32/idb_std_small.bmp`
- **Purpose:** Compiled bitmap strip for standard small toolbar images (likely `IDB_STD_SMALL_COLOR`).
- **Key symbols/config:** 32-bit BMP with bitfields; geometry matches a **16px-tall strip** with **15 slots** (240/16).
- **Dependencies/integration:** Paired with the large variant; slot order must stay identical to preserve `STD_*` index semantics.
- **Risks/study notes:** Any mismatch vs. large strip (count/order) causes inconsistent icons across toolbar size modes.

### FILE: `sources/gaming/wine/dlls/comctl32/idb_std_small.svg`
- **Purpose:** Editable source for the small standard strip.
- **Key symbols/config:** Root id `bitmap:240-32`, `width="240" height="16"`; tile atlas is mostly embedded PNG `<image>` cells (`16x16` stride), plus vector group (`layer1`) for one composite icon.
- **Dependencies/integration:** Inkscape-generated gradients (`linearGradient9838/9844`, `radialGradient9841`) and data URI images; exported to BMP at build/update time.
- **Risks/study notes:** Mixed vector+raster workflow makes consistency checks important (anti-aliasing, pixel snapping, and slot boundaries).

### FILE: `sources/gaming/wine/dlls/comctl32/idb_view_large.bmp`
- **Purpose:** Compiled bitmap strip for large “view” toolbar images (likely `IDB_VIEW_LARGE_COLOR`).
- **Key symbols/config:** 32-bit BMP; dimensions align with **24px tiles** and **12 slots** (288/24).
- **Dependencies/integration:** Used by standard toolbar/view image loaders; intended index mapping corresponds to `VIEW_*` constants.
- **Risks/study notes:** Visual semantics are index-driven; changing tile order breaks commands like “Details/List/Sort/New Folder”.

### FILE: `sources/gaming/wine/dlls/comctl32/idb_view_large.svg`
- **Purpose:** Editable source for the large view strip.
- **Key symbols/config:** Root id `bitmap:288-32`, `width="288" height="24"`; mostly vector groups (`g5425`, `g5459`, `g5519`, `g5570`, `g5617`, `g5648`, `g5694`, `g5871`, `g5917`) with many reusable gradients, plus a few embedded PNG icons near the end.
- **Dependencies/integration:** Heavily gradient/ID driven; designed as a multi-icon atlas feeding BMP export.
- **Risks/study notes:** Large defs graph and transformed groups increase maintenance complexity; regression-prone for tiny coordinate edits.

### FILE: `sources/gaming/wine/dlls/comctl32/idb_view_small.bmp`
- **Purpose:** Compiled bitmap strip for small “view” toolbar images (likely `IDB_VIEW_SMALL_COLOR`).
- **Key symbols/config:** 32-bit BMP; geometry corresponds to **16px tiles** and **12 slots** (192/16).
- **Dependencies/integration:** Small counterpart of `idb_view_large.bmp`; must preserve slot parity with large strip.
- **Risks/study notes:** If small/large strips diverge in ordering, UI mode switches show wrong icons for the same command index.

### FILE: `sources/gaming/wine/dlls/comctl32/idb_view_small.svg`
- **Purpose:** Editable source for the small view strip.
- **Key symbols/config:** Root id `bitmap:192-32`, `width="192" height="16"`; vector-heavy groups over a 16px grid, plus embedded PNG images for several slots.
- **Dependencies/integration:** Inkscape IDs and gradient references (`linearGradient*`, `radialGradient*`) are structural; exports to BMP atlas.
- **Risks/study notes:** Dense transformed geometry at small size is sensitive to subpixel drift; re-export tooling/version changes can alter sharpness.

### FILE: `sources/gaming/wine/dlls/comctl32/idc_copy.cur`
- **Purpose:** Compiled cursor resource for copy operation feedback (`IDC_COPY`-style cursor).
- **Key symbols/config:** CUR directory header indicates **type=cursor** and **6 images** (multi-size set, typically 64/48/32 plus fallback forms); includes bitmap payloads and masks.
- **Dependencies/integration:** Loaded by cursor APIs/resource loader; hotspot comes from CUR entry metadata and must match SVG source expectations.
- **Risks/study notes:** Binary cursor edits are hard to audit; hotspot/alpha mistakes cause visible drag-drop UX bugs.

### FILE: `sources/gaming/wine/dlls/comctl32/idc_copy.svg`
- **Purpose:** Authoring source for multi-resolution copy cursor resource.
- **Key symbols/config:** Explicit hotspot markers (`hotspot:64`, `hotspot:48`, `hotspot:32`), cursor bounds (`cursor:64-32`, `cursor:48-32`, `cursor:32-32`), and vector cursor artwork with green plus badge; also includes embedded pre-rendered PNG cursors.
- **Dependencies/integration:** Inkscape-oriented layout conventions are used to define per-size frames/hotspots before CUR generation.
- **Risks/study notes:** Hotspot rectangle placement is critical; desync between vector art and embedded PNG frames can produce inconsistent cursor appearance across sizes.

