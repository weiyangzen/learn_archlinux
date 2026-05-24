# Research: sources/desktop/qtbase/examples/widgets/widgets/tablet/images/cursor-felt-marker.png

Source group: `group-013721-125a235f1917`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/examples/widgets/widgets/tablet/images/cursor-airbrush.png`
- **Purpose**: Cursor artwork for the tablet example’s *airbrush* tool mode.
- **Important symbols/configuration**:
  - PNG `IHDR`: `31x32`, `bit depth 8`, `color type 3` (indexed/palette).
  - Contains `PLTE` and `tRNS` chunks, so palette + transparency are used.
- **Dependencies**:
  - Consumed via Qt image loading (`QImage`/`QPixmap`/`QCursor`) through PNG support.
  - Tied to whichever example code maps tool state to `cursor-airbrush.png`.
- **Integration role**: UX asset, not logic; switches cursor visual when airbrush is selected.
- **Risks**:
  - Small non-standard cursor size may scale differently on HiDPI.
  - Palette/transparency handling can look different across platforms/themes.
  - No explicit embedded author/license metadata visible in chunk excerpt.
- **Study notes**:
  - Verify hotspot is set in code (image alone does not encode cursor hotspot behavior in Qt usage).
  - Check runtime references for exact filename match and fallback behavior if asset missing.

### FILE: `sources/desktop/qtbase/examples/widgets/widgets/tablet/images/cursor-eraser.png`
- **Purpose**: Cursor artwork for *eraser* tool mode.
- **Important symbols/configuration**:
  - PNG `IHDR`: `30x32`, `bit depth 8`, `color type 3` (indexed).
  - Rich `tEXt` metadata: title `eraser`, author `crisg`, source OpenClipart URL, CC0 dedication, creation time `2013-11-01T15:40:32`, software `Inkscape`.
- **Dependencies**:
  - Qt PNG decoding path plus tool-to-cursor mapping in tablet example.
- **Integration role**: Visual indicator for eraser selection; likely swapped dynamically with other tool cursors.
- **Risks**:
  - Provenance is good (CC0 metadata present), but URL rot risk if source link is later used for audits.
  - Indexed palette + many color entries can complicate manual edits.
- **Study notes**:
  - Keep attribution metadata if repository policy preserves third-party provenance even for CC0 assets.
  - Confirm alpha edge quality on Linux/X11/Wayland and Windows cursor rendering paths.

### FILE: `sources/desktop/qtbase/examples/widgets/widgets/tablet/images/cursor-felt-marker.png`
- **Purpose**: Cursor artwork for *felt marker* tool mode.
- **Important symbols/configuration**:
  - PNG `IHDR`: `48x48`, `bit depth 8`, `color type 4` (grayscale + alpha).
  - Larger than other cursor files; includes alpha without palette (`PLTE` not required for type 4).
- **Dependencies**:
  - Qt image plugin support for PNG with alpha.
  - Tool-selection code that chooses `cursor-felt-marker.png`.
- **Integration role**: High-detail cursor variant for marker tool.
- **Risks**:
  - Size mismatch (`48x48` vs ~`31x32` others) can create inconsistent perceived cursor scale/hotspot.
  - Grayscale+alpha asset may visually diverge from palette-based cursors.
- **Study notes**:
  - Validate consistent hotspot and visual baseline against airbrush/pencil/eraser at 1x and 2x scale.
  - If normalizing cursor set, decide whether to keep mixed color formats or convert for consistency.

### FILE: `sources/desktop/qtbase/examples/widgets/widgets/tablet/images/cursor-pencil.png`
- **Purpose**: Cursor artwork for *pencil* tool mode.
- **Important symbols/configuration**:
  - PNG `IHDR`: `31x32`, `bit depth 8`, `color type 3` (indexed).
  - Includes `PLTE` and `tRNS`; large palette block suggests detailed indexed shading.
- **Dependencies**:
  - Qt cursor/image loading; filename-based linkage from tablet tool logic.
- **Integration role**: Default/primary drawing cursor candidate in tablet example workflow.
- **Risks**:
  - Indexed palette can introduce banding or edit friction compared to RGBA assets.
  - Inconsistent format/size across cursor pack may cause maintenance drift.
- **Study notes**:
  - Cross-check all four cursor assets for uniform hotspot conventions in code.
  - If refactoring assets, test that Qt’s cursor creation preserves transparency edges and click precision.

