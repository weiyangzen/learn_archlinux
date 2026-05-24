# Research: sources/desktop/plasma-workspace/wallpapers/image/plugin/autotests/testdata/customaccentcolor/case2/metadata.json

Source group: `group-013185-e1d3e6fc9458`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/wallpapers/image/plugin/autotests/testdata/customaccentcolor/case2/metadata.json`

### Purpose
Test fixture metadata for a Plasma image wallpaper plugin case that validates handling of a **custom accent color** (`green`) in autotests.

### Important symbols / configuration
- `KPlugin.Id`: `CustomAccentColorWallpaperTest`  
  - Unique plugin identifier used by plugin-loading/test logic.
- `KPlugin.License`: `CC-BY-SA-4.0`  
  - Declares licensing for this test plugin metadata.
- `KPlugin.Name`: `CustomAccentColorWallpaperTest (Don't translate)`  
  - Human-readable test name; explicit non-translation hint avoids locale-sensitive expectations.
- `X-KDE-PlasmaImageWallpaper-AccentColor`: `green`  
  - KDE-specific extension key under test; expected to drive accent-color behavior for this case.

### Dependencies
- KDE/Plasma plugin metadata parsing (`KPlugin` schema conventions).
- Image wallpaper plugin test harness that reads `metadata.json` under autotest testdata.
- Logic that consumes `X-KDE-PlasmaImageWallpaper-AccentColor`.

### Integration role
- Acts as **case-specific input data** (case2) in repository autotests, likely compared against other cases with different/missing accent keys.
- Supports regression coverage for custom accent-color parsing and propagation.

### Risks
- String-based color value (`"green"`) depends on accepted color-name parsing rules; parser changes could break expectations.
- Hardcoded plugin `Id`/`Name` coupling with tests can cause brittle failures if renamed without updating assertions.
- Non-translatable name note helps, but any i18n/path-dependent assumptions in tests remain potential fragility points.

### Study notes
- Pair this file with sibling case metadata files and corresponding test code to map expected pass/fail matrix.
- Verify whether accepted accent formats include only named colors or also hex/RGB; this case alone only proves named-color path.
- Check where `X-KDE-PlasmaImageWallpaper-AccentColor` is read to confirm fallback/default behavior when absent/invalid.

