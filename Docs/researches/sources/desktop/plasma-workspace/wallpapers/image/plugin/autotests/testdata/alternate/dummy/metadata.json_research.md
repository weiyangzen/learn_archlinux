# Research: sources/desktop/plasma-workspace/wallpapers/image/plugin/autotests/testdata/alternate/dummy/metadata.json

Source group: `group-013178-4bcc4ba0fa92`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/wallpapers/image/plugin/autotests/testdata/alternate/dummy/metadata.json`

### Purpose
Test fixture metadata for a dummy wallpaper plugin in Plasma Workspace autotests. It provides minimal `KPlugin` fields so tests can validate plugin discovery/selection behavior against an alternate test wallpaper.

### Important symbols / configuration
- `KPlugin.Id`: `Azul-openSUSE`
  - Primary identifier likely used by plugin lookup logic in tests.
- `KPlugin.Name`: `Dummy wallpaper (For test purpose, don't translate!)`
  - Explicitly marked non-translatable to keep assertions stable.
- `KPlugin.License`: `GPLv2`
- `KPlugin.Authors[0]`:
  - `Name`: `openSUSE Artwork Team`
  - `Email`: `opensuse-artwork@opensuse.org`

### Dependencies
- JSON parsing by KDE plugin metadata loaders (via `KPlugin` schema expectations).
- Autotest code that reads this file from the `testdata/alternate/dummy` path.

### Integration role
Acts as part of a controlled test dataset for the image wallpaper plugin tests, likely paired with other metadata/assets to simulate multiple wallpaper candidates and verify deterministic behavior.

### Risks
- Changing `Id` or `Name` can silently break tests that assert exact strings.
- Localization tooling could accidentally alter the “don’t translate” string and destabilize assertions.
- If metadata schema expectations evolve, this minimal file may become insufficient for newer tests.

### Study notes
- When debugging related test failures, first verify path resolution and exact `KPlugin.Id`.
- Compare with sibling test metadata files to understand what fields are required vs optional in current autotest coverage.

