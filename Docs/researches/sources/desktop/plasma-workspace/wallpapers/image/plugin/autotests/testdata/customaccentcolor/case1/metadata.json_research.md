# Research: sources/desktop/plasma-workspace/wallpapers/image/plugin/autotests/testdata/customaccentcolor/case1/metadata.json

Source group: `group-013183-404ff389b677`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/wallpapers/image/plugin/autotests/testdata/customaccentcolor/case1/metadata.json`

**Purpose**
- Test fixture metadata for a Plasma image wallpaper plugin case (`case1`) focused on custom accent color behavior.
- Likely used by autotests under `plugin/autotests` to verify parsing/selection of accent colors for light vs dark modes.

**Important symbols / configuration**
- `KPlugin.Id`: `CustomAccentColorWallpaperTest`
- `KPlugin.License`: `CC-BY-SA-4.0`
- `KPlugin.Name`: `CustomAccentColorWallpaperTest (Don't translate)` (explicitly marked non-translatable in string content)
- `X-KDE-PlasmaImageWallpaper-AccentColor`:
  - `Light`: `red`
  - `Dark`: `cyan`

**Dependencies**
- KDE/Plasma plugin metadata reader (expects `KPlugin` structure).
- Image wallpaper plugin logic that consumes `X-KDE-PlasmaImageWallpaper-AccentColor`.
- Test harness that loads fixture metadata from this path.

**Integration role**
- Acts as controlled input in automated tests for wallpaper accent-color extraction and theme-variant mapping (`Light`/`Dark`).
- Helps ensure plugin metadata keys are interpreted correctly in the wallpaper subsystem.

**Risks / edge cases**
- Uses color names (`red`, `cyan`) rather than explicit hex values; parsing behavior depends on accepted color formats.
- Custom key namespace (`X-KDE-PlasmaImageWallpaper-AccentColor`) must match implementation exactly; typos/case changes would silently break expectations.
- Fixture-specific `KPlugin.Id` collisions could confuse tests if IDs are assumed unique across fixtures.

**Study notes**
- Compare with sibling cases in `customaccentcolor` to infer accepted value formats and fallback behavior.
- Trace where this metadata key is read in plugin code to confirm precedence vs computed accent colors.
- Verify whether tests assert strict color equality, normalization, or conversion across themes.

