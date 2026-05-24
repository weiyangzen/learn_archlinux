# Research: sources/gaming/wine/dlls/aero.msstyles/blue_checkbox_16px.bmp

Source group: `group-018431-7f6e06c7a87f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/aero.msstyles/Makefile.in`
- **Purpose**: Build manifest for the `aero.msstyles` resource-only module (Wine Aero visual style assets).
- **Important symbols/config**:
  - `MODULE = aero.msstyles`
  - `EXTRADLLFLAGS = -Wb,--data-only` (no executable code expected)
  - Version metadata (`VER_FILEDESCRIPTION_STR`, `VER_PRODUCTVERSION`)
  - Huge `SOURCES` list of `aero.rc` plus SVG assets.
- **Dependencies**: Depends on Wine build rules that compile `aero.rc` and transform/source SVGs into BMP resources referenced by the RC.
- **Integration role**: Declares the full asset inventory used by the style DLL package.
- **Risks**:
  - Large manual list is drift-prone (missing/extra assets can silently break specific control states).
  - Name consistency with `aero.rc` is critical.
- **Study notes**: This is the authoritative “what gets built” list; compare it against RC `ImageFile*` usage when debugging missing themed visuals.

## `sources/gaming/wine/dlls/aero.msstyles/aero.rc`
- **Purpose**: Core theme definition and resource binding for Aero style: colors, metrics, control-part properties, DPI variants, and bitmap resource declarations.
- **Important symbols/config**:
  - Theme metadata resources: `PACKTHEM_VERSION`, `COLORNAMES`, `SIZENAMES`, `FILERESNAMES`, `THEMES_INI`, `BLUE_INI`.
  - `BLUE_INI` defines sectioned visual-style properties (`[Button.*]`, `[ComboBox.*]`, `[Window.*]`, etc.).
  - Widespread DPI scaling config via `ImageSelectType = Dpi`, `MinDpi1..7`, `TrueSizeScalingType`.
  - Resource linkage at bottom: many `BITMAP "xxx.bmp"` entries with `/* @makedep */`.
- **Dependencies**:
  - `resources.h` IDs (`IDS_*`).
  - BMP files generated/provided from same directory (many are sourced from SVG counterparts).
  - Wine theming runtime parsing of msstyles/INI-like sections.
- **Integration role**: Single control plane mapping UI part/state names to concrete bitmaps and style behavior.
- **Risks**:
  - **High drift surface**: many repeated DPI/state tables.
  - Visible naming mismatches in provided text (e.g., some sections reference `*_46px.bmp` while manifests/resources show `*_45px.bmp`), which can cause missing asset lookups.
  - Duplicate keys seen in `Explorer::TreeView.Glyph` (`ImageFile4`/`ImageFile5` repeated), suggesting potential overwrite/mis-index issues.
- **Study notes**:
  - For bug hunts, start from failing part name (e.g., `[ScrollBar.ArrowBtn]`) then trace `ImageFile*` → bitmap declaration → source asset.
  - `TransitionDurations` matrices are a recurring pattern for state transitions.

## `sources/gaming/wine/dlls/aero.msstyles/blue_button.bmp`
- **Purpose**: Raster sprite sheet for button visuals consumed by `[Button.Pushbutton]`.
- **Important symbols/config**:
  - BMP header indicates a packed bitmap; dimensions align with SVG sibling (`22x138`), matching 6 vertically stacked states (`ImageCount=6` in RC).
- **Dependencies**: Referenced by `ImageFile = blue_button.bmp` in `aero.rc`.
- **Integration role**: Runtime-rendered source for push button state backgrounds.
- **Risks**:
  - Binary asset is opaque in diffs; regressions are hard to review without rendering.
  - If regenerated with different encoding/alpha behavior, appearance can shift subtly.
- **Study notes**: Treat as build artifact paired with `blue_button.svg`; inspect visually rather than by raw bytes.

## `sources/gaming/wine/dlls/aero.msstyles/blue_button.svg`
- **Purpose**: Editable vector master for `blue_button.bmp`.
- **Important symbols/config**:
  - `id="bitmap:22-32"`, explicit `width="22" height="138"`.
  - Six rounded-rect slices stacked vertically, matching button state strip semantics.
  - Color palette aligns with Aero blue scheme (`#3096fa`, `#2979ff`, neutral grays).
- **Dependencies**: Converted to BMP during asset pipeline; referenced indirectly via RC bitmap binding.
- **Integration role**: Human-maintainable source of truth for button visuals.
- **Risks**:
  - Minor geometry/stroke changes can shift 9-slice behavior with `SizingMargins`.
- **Study notes**: Edit here (not BMP) for maintainability; keep slice count/ordering consistent with RC `ImageCount`.

## `sources/gaming/wine/dlls/aero.msstyles/blue_checkbox_13px.bmp`
- **Purpose**: 13px checkbox state strip bitmap.
- **Important symbols/config**:
  - Header-visible dimensions match `13x260`, consistent with 20 stacked states (`ImageCount=20`).
- **Dependencies**: Used by `[Button.Checkbox]` as `ImageFile1` (96 DPI tier).
- **Integration role**: Small-DPI checkbox rendering (unchecked/checked/mixed and variant states).
- **Risks**:
  - Any state order mismatch vs RC expectations breaks semantic mapping.
- **Study notes**: Validate frame ordering against SVG, since binary inspection is impractical.

## `sources/gaming/wine/dlls/aero.msstyles/blue_checkbox_13px.svg`
- **Purpose**: Vector master for 13px checkbox strip.
- **Important symbols/config**:
  - `id="bitmap:13-24"`, `width="13" height="260"` => 20 frames.
  - Contains multiple glyph variants: check marks, mixed bars, and X marks (for excluded/error-like states).
  - Frame border colors encode normal/hot/pressed/disabled style variants.
- **Dependencies**: Feeds BMP used by RC `ImageFile1`.
- **Integration role**: Defines 13px checkbox visuals for base DPI.
- **Risks**:
  - Reordering frames or changing count breaks RC state indexing.
- **Study notes**: Keep exact frame count (20) and vertical layout invariant when editing.

## `sources/gaming/wine/dlls/aero.msstyles/blue_checkbox_16px.bmp`
- **Purpose**: 16px checkbox state strip bitmap.
- **Important symbols/config**:
  - Dimensions align with `16x320` (20 stacked states).
- **Dependencies**: Mapped in RC as `ImageFile2` for checkbox DPI selection.
- **Integration role**: 120 DPI-tier checkbox rendering.
- **Risks**:
  - Visual drift across DPI tiers if not synchronized with 13/20/26+ variants.
- **Study notes**: Compare this asset with 13px/20px siblings for consistent stroke/glyph proportions.

## `sources/gaming/wine/dlls/aero.msstyles/blue_checkbox_16px.svg`
- **Purpose**: Vector master for 16px checkbox strip.
- **Important symbols/config**:
  - `id="bitmap:16-24"`, `width="16" height="320"` => 20-state vertical atlas.
  - Includes matching state families (unchecked/checked/mixed/X) with Aero blue and disabled tones.
- **Dependencies**: Converted to `blue_checkbox_16px.bmp`; RC selects it by MinDpi thresholds.
- **Integration role**: Maintains crisp mid-DPI checkbox visuals.
- **Risks**:
  - Inconsistent icon centering/line weight across states becomes obvious at this size.
- **Study notes**: Use this as mid-point reference when tuning cross-DPI checkbox style consistency.

## `sources/gaming/wine/dlls/aero.msstyles/blue_checkbox_20px.bmp`
- **Purpose**: 20px checkbox state strip bitmap.
- **Important symbols/config**:
  - Dimensions align with `20x400` (20 stacked states).
- **Dependencies**: Referenced in RC as `ImageFile3` for higher DPI checkbox rendering.
- **Integration role**: High-DPI checkbox state visuals.
- **Risks**:
  - If DPI mapping (`MinDpi*`) changes, this asset may be selected unexpectedly and expose quality issues.
- **Study notes**: Ensure per-frame semantics remain identical to 13px/16px strips.

## `sources/gaming/wine/dlls/aero.msstyles/blue_checkbox_20px.svg`
- **Purpose**: Vector master for 20px checkbox strip.
- **Important symbols/config**:
  - `id="bitmap:20-24"`, `width="20" height="400"` confirms 20-frame atlas.
  - Uses scaled grouping and explicit stroke widths to preserve shape fidelity at larger size.
- **Dependencies**: Rasterized to BMP and consumed by checkbox DPI selection in RC.
- **Integration role**: Provides high-resolution checkbox state definitions.
- **Risks**:
  - Complex transforms can introduce slight rasterization differences versus lower-size assets.
- **Study notes**: When debugging checkbox-state issues, verify all size atlases keep identical frame ordering and state semantics.

