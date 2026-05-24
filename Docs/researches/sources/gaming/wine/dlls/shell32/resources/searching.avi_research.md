# Research: sources/gaming/wine/dlls/shell32/resources/searching.avi

Source group: `group-019458-9d817b7bfc43`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/shell32/resources/search.svg`
- **Purpose:** Master search/magnifier icon sheet for multiple target sizes/variants (256, 48, 32, 16).
- **Important symbols/configuration:** Large `<defs>` block with reusable gradients; repeated grouped drawings (`g1772`, `g1772-1`, `g1772-1-1`) scaled/translated per size; marker rects like `id="icon:256-32"`, `icon:48-32`, etc; embedded PNG `<image>` fallbacks (`icon:*-(8|4)`).
- **Dependencies:** SVG 1.1 + `xlink`; renderer support for gradients/transforms and embedded base64 PNG.
- **Integration role:** Source-style asset for shell32 icon resources; likely paired with `.ico` outputs and/or resource build tooling.
- **Risks:** High duplication (many copied gradients/paths), easy to desync per-size variants, large inline PNG payloads, manual edits are error-prone.
- **Study notes:** Metadata shows Jakub Steiner + CC0/public-domain source; naming pattern `icon:<size>-<depth>` appears to map size/bit-depth variants.

### FILE: `sources/gaming/wine/dlls/shell32/resources/searching.avi`
- **Purpose:** Animated “searching” resource (likely explorer/search UI animation).
- **Important symbols/configuration:** RIFF/AVI container with `hdrl`, `avih`, `strl`, `strh`, `strf`, `movi`, `idx1`; video stream uses `00db` chunks; header indicates about **80x50**, **16-bit** frame format; index shows **2 frames**.
- **Dependencies:** AVI parser/decoder in shell/UI path; expects classic RIFF AVI support.
- **Integration role:** Legacy animation resource consumed by shell32 visual states.
- **Risks:** Binary-only asset (hard to diff/review), old AVI format compatibility concerns, unusual resolution may rely on UI-side scaling assumptions.
- **Study notes:** Large `JUNK` padding suggests alignment/packing for resource embedding.

### FILE: `sources/gaming/wine/dlls/shell32/resources/security.ico`
- **Purpose:** Compiled multi-resolution security/read-only emblem icon.
- **Important symbols/configuration:** ICO directory indicates multiple images (count appears 10); mixed BMP-style icon entries and PNG-compressed payload(s), including high-res entry.
- **Dependencies:** Windows ICO loader semantics (size/bit-depth selection + AND mask handling for BMP entries).
- **Integration role:** Runtime-ready binary icon resource for shell32.
- **Risks:** Binary opacity, hard merge/conflict handling, possible mismatch vs corresponding SVG source over time.
- **Study notes:** Contains embedded metadata blocks and palette/bitmap data for several depth tiers (e.g., 32/8/4-bit style variants).

### FILE: `sources/gaming/wine/dlls/shell32/resources/security.svg`
- **Purpose:** Vector source for security/read-only lock emblem across multiple icon sizes.
- **Important symbols/configuration:** Gradient/shadow system (`linearGradient5048`, `radialGradient671*`), lock shape path (`path2086` and scaled variants), size markers (`icon:256-32`, `icon:48-32`, `icon:32-32`), embedded PNG fallbacks for smaller/depth-specific variants.
- **Dependencies:** SVG renderer with gradient + transform support; `xlink` for embedded PNG.
- **Integration role:** Editable source asset corresponding to `security.ico`.
- **Risks:** Duplicate gradient definitions for each size block, embedded raster fallbacks can drift from vector master.
- **Study notes:** Metadata includes CC0/public-domain attribution and “Read Only Emblem” tags.

### FILE: `sources/gaming/wine/dlls/shell32/resources/shield.ico`
- **Purpose:** Compiled shield emblem ICO used for protected/security/UAC-like shell visuals.
- **Important symbols/configuration:** Multi-image ICO with several sizes/depths plus large PNG-compressed image entry; includes classic BMP icon structures and masks.
- **Dependencies:** ICO selection logic in shell/UI depending on requested size and color depth.
- **Integration role:** Shipping binary icon consumed directly by resource loader.
- **Risks:** Large opaque binary; difficult provenance for generated entries; potential inconsistency with `shield.svg`.
- **Study notes:** Entry table suggests broad compatibility coverage (small to large sizes, indexed + truecolor).

### FILE: `sources/gaming/wine/dlls/shell32/resources/shield.svg`
- **Purpose:** Vector source sheet for shield emblem with multiple presentation sizes.
- **Important symbols/configuration:** Gradients (`linearGradient17`, radial sets), vector shield groups for 16/32/48/256 targets, explicit size marker rects (`icon:*`), embedded PNG images for depth-specific variants.
- **Dependencies:** SVG 1.1 + `xlink`; Inkscape-oriented authoring metadata.
- **Integration role:** Human-editable master asset likely used to regenerate/update ICO resources.
- **Risks:** Mixed source styles (vector + embedded raster), repeated gradient aliases (`radialGradient5/6/7...`), potential tool-version churn.
- **Study notes:** Shows newer authoring traces (Inkscape/GIMP metadata in embedded PNG chunks), indicating this file has seen later refreshes.

### FILE: `sources/gaming/wine/dlls/shell32/resources/shortcut.ico`
- **Purpose:** Compiled shortcut overlay/emblem ICO (arrow/link marker style).
- **Important symbols/configuration:** ICO with multiple entries (small/medium/large and multiple bit depths), includes PNG-compressed high-res item and indexed/BMP variants.
- **Dependencies:** ICO decoder + overlay composition path in shell icon rendering.
- **Integration role:** Runtime overlay icon resource for shortcut indication.
- **Risks:** Binary edit difficulty; overlay icons are visually sensitive (small shifts/alpha issues are noticeable); possible drift from SVG source.
- **Study notes:** Embedded metadata timestamps indicate historical regeneration cycles.

### FILE: `sources/gaming/wine/dlls/shell32/resources/shortcut.svg`
- **Purpose:** Vector source for shortcut overlay emblem in multiple sizes.
- **Important symbols/configuration:** Inkscape/sodipodi metadata; radial gradient definitions (`radialGradient2947`, `2991`), per-size blocks with `icon:16/32/48-32` markers, embedded PNG fallbacks for `-8` and `-4` variants.
- **Dependencies:** SVG renderer with transforms/gradients; build/resource pipeline that maps icon IDs to target outputs.
- **Integration role:** Editable canonical asset paired with `shortcut.ico`.
- **Risks:** Heavy embedded raster content and duplicated definitions increase maintenance burden; tool-specific metadata noise can create non-functional diffs.
- **Study notes:** Structure mirrors other shell32 icon sheets, suggesting a standardized asset-pack pattern across this directory.

