# Research: sources/desktop/qtbase/tests/manual/examples/widgets/widgets/icons/images/monkey_off_128x128.png

Source group: `group-017170-3fceb851ee19`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/manual/examples/widgets/widgets/icons/images/designer.png`
- **Purpose:** Generic sample icon for the Qt Widgets `icons` manual example.
- **Important symbols/config:** PNG `128x128`, `8-bit RGBA`, `3604 bytes`; observed chunks: `IHDR/IDAT/IEND`.
- **Dependencies:** Loaded via `QImage` and passed into `QIcon::addPixmap()` in `mainwindow.cpp`.
- **Integration role:** No `_on/_dis/_act/_sel` token in filename, so `guessModeStateAct` defaults it to `Mode=Normal`, `State=Off`.
- **Risks:** Large base size with no `@2x` variant may be resampled for many target icon sizes.
- **Study notes:** Good baseline for “single large RGBA source” behavior in preview scaling.

## `sources/desktop/qtbase/tests/manual/examples/widgets/widgets/icons/images/find_disabled.png`
- **Purpose:** Disabled-state variant in the sample set.
- **Important symbols/config:** PNG `22x22`, `8-bit gray+alpha`, `501 bytes`; includes `gAMA`, `tEXt Software=Adobe ImageReady`.
- **Dependencies:** Same `QImage`/`QIcon` loading path.
- **Integration role:** Filename contains `_dis`, so auto-mapped to `QIcon::Disabled` when guessing is enabled.
- **Risks:** Gray+alpha format differs from palette/RGBA peers; visual output may differ slightly by backend/style conversion.
- **Study notes:** Useful for checking Qt mode substitution behavior and disabled rendering fidelity.

## `sources/desktop/qtbase/tests/manual/examples/widgets/widgets/icons/images/find_normal.png`
- **Purpose:** Normal-state partner to `find_disabled`.
- **Important symbols/config:** PNG `22x22`, `8-bit indexed (colormap)`, `838 bytes`; has `PLTE` + `tRNS`.
- **Dependencies:** Same icon assembly pipeline.
- **Integration role:** No mode/state token, so defaults to `Normal/Off`.
- **Risks:** Indexed transparency (`tRNS`) can expose palette-edge artifacts under scaling.
- **Study notes:** Good for comparing indexed+alpha-key path vs grayscale+alpha (`find_disabled`).

## `sources/desktop/qtbase/tests/manual/examples/widgets/widgets/icons/images/monkey_off_128x128.png`
- **Purpose:** “Off” state monkey icon at largest sample resolution.
- **Important symbols/config:** PNG `128x128`, `8-bit RGBA`, `7045 bytes`.
- **Dependencies:** Used as one candidate pixmap in composed `QIcon`.
- **Integration role:** `_off` is not explicitly parsed; still lands in `State=Off` by default.
- **Risks:** If user disables guessing and misassigns state, semantics can invert in preview.
- **Study notes:** Pair with `monkey_on_128x128.png` to validate explicit on/off state switching.

## `sources/desktop/qtbase/tests/manual/examples/widgets/widgets/icons/images/monkey_off_16x16.png`
- **Purpose:** Smallest “off” monkey source.
- **Important symbols/config:** PNG `16x16`, `8-bit RGBA`, `683 bytes`.
- **Dependencies:** Same runtime file loading.
- **Integration role:** Default `Normal/Off` unless user edits table mode/state.
- **Risks:** Missing `@2x` file means high-DPI may use scaling instead of density-specific asset.
- **Study notes:** Useful for testing “small native source chosen vs upscaled larger source”.

## `sources/desktop/qtbase/tests/manual/examples/widgets/widgets/icons/images/monkey_off_32x32.png`
- **Purpose:** Mid-size “off” monkey source.
- **Important symbols/config:** PNG `32x32`, `8-bit RGBA`, `1609 bytes`.
- **Dependencies:** Same icon composition.
- **Integration role:** Default `Normal/Off`.
- **Risks:** Could dominate selection around nearby requested sizes, affecting interpolation quality.
- **Study notes:** Common breakpoint size for toolbar/list icon experiments.

## `sources/desktop/qtbase/tests/manual/examples/widgets/widgets/icons/images/monkey_off_64x64.png`
- **Purpose:** Larger “off” monkey source.
- **Important symbols/config:** PNG `64x64`, `8-bit RGBA`, `3533 bytes`.
- **Dependencies:** Same pipeline.
- **Integration role:** Default `Normal/Off`.
- **Risks:** If only this file is selected, small-icon preview can look softer than native 16/32 assets.
- **Study notes:** Good for observing downscale filtering differences across Qt styles.

## `sources/desktop/qtbase/tests/manual/examples/widgets/widgets/icons/images/monkey_on_128x128.png`
- **Purpose:** “On” state monkey icon at large size.
- **Important symbols/config:** PNG `128x128`, `8-bit RGBA`, `6909 bytes`.
- **Dependencies:** Same `QImage` -> `QIcon` path.
- **Integration role:** `_on` token is parsed, so defaults to `State=On`.
- **Risks:** If selected without matching `_off` set, toggled UI states can look inconsistent.
- **Study notes:** Pair-check with `monkey_off_128x128` for state transition clarity.

## `sources/desktop/qtbase/tests/manual/examples/widgets/widgets/icons/images/monkey_on_16x16.png`
- **Purpose:** Small “on” monkey source.
- **Important symbols/config:** PNG `16x16`, `8-bit RGBA`, `681 bytes`.
- **Dependencies:** Same loading/composition path.
- **Integration role:** Auto-assigned `State=On` due `_on`.
- **Risks:** Tiny delta vs off-state may be hard to perceive at UI scale.
- **Study notes:** Good candidate for state legibility testing at minimum icon sizes.

## `sources/desktop/qtbase/tests/manual/examples/widgets/widgets/icons/images/monkey_on_32x32.png`
- **Purpose:** Mid-size “on” monkey source.
- **Important symbols/config:** PNG `32x32`, `8-bit RGBA`, `1577 bytes`.
- **Dependencies:** Same pipeline.
- **Integration role:** Auto `State=On`.
- **Risks:** Mixed-size set quality depends on Qt source-size selection heuristics.
- **Study notes:** Often easiest size to visually validate mode/state table edits.

## `sources/desktop/qtbase/tests/manual/examples/widgets/widgets/icons/images/monkey_on_64x64.png`
- **Purpose:** Larger “on” monkey source.
- **Important symbols/config:** PNG `64x64`, `8-bit RGBA`, `3479 bytes`.
- **Dependencies:** Same runtime loading and icon assembly.
- **Integration role:** Auto `State=On`.
- **Risks:** No explicit color-profile chunks detected; cross-tool color appearance may vary slightly.
- **Study notes:** Useful in high-DPI preview where devicePixelRatio changes during runtime.

## `sources/desktop/qtbase/tests/manual/examples/widgets/widgets/icons/images/qt_extended_16x16.png`
- **Purpose:** Qt Extended icon sample at 16px for multi-size icon selection demos.
- **Important symbols/config:** PNG `16x16`, `8-bit indexed`, `1263 bytes`; has `PLTE/tRNS`, `tEXt Software=Adobe ImageReady`, embedded `iTXt XML:com.adobe.xmp`.
- **Dependencies:** Same icon-loading path; interacts with size selection behavior in `QIcon`.
- **Integration role:** No naming tokens; defaults `Normal/Off`.
- **Risks:** Embedded XMP metadata increases non-pixel payload.
- **Study notes:** Compare with 32/48 variants to study source-pixmap choice at neighboring target sizes.

## `sources/desktop/qtbase/tests/manual/examples/widgets/widgets/icons/images/qt_extended_32x32.png`
- **Purpose:** Primary mid-size Qt Extended sample for resolution-selection behavior.
- **Important symbols/config:** PNG `32x32`, `8-bit indexed`, `15518 bytes`; includes large `iTXt` XMP block, plus `pHYs`, `cHRM`, `PLTE/tRNS`.
- **Dependencies:** Same runtime loading and icon synthesis.
- **Integration role:** Default `Normal/Off`.
- **Risks:** Very large file for tiny bitmap (metadata-heavy), which can skew repo/storage and load-time comparisons.
- **Study notes:** Best file for studying metadata stripping impact with no visual change.

## `sources/desktop/qtbase/tests/manual/examples/widgets/widgets/icons/images/qt_extended_48x48.png`
- **Purpose:** Larger Qt Extended sample for multi-resolution icon rendering tests.
- **Important symbols/config:** PNG `48x48`, `8-bit indexed`, `789 bytes`; includes `PLTE/tRNS` (no obvious text/XMP chunk in extracted strings).
- **Dependencies:** Same icon path.
- **Integration role:** Default `Normal/Off`.
- **Risks:** Indexed transparency can show edge aliasing when scaled up/down.
- **Study notes:** Together with 16/32 assets, this file helps observe which source `QIcon` picks at non-exact target sizes.

### Cross-file integration notes
- These files are not embedded as Qt resources in this example; they are loaded from disk through `SRCDIR/images` (`CMakeLists.txt` and `icons.pro` define `SRCDIR`).
- `guessModeStateAct` mapping is filename-based: `_act`, `_dis`, `_sel`, `_on`; `_off` is not parsed, relying on default `Off`.
- No `@2x` siblings are present for this set, so high-DPI behavior depends on available base sizes and runtime scaling.

