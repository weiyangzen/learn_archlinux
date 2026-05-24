# Research: sources/desktop/plasma-workspace/wallpapers/image/plugin/autotests/testdata/default/brokenpackage/metadata.json

Source group: `group-013193-8c777fcfdc2d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/wallpapers/image/plugin/autotests/testdata/default/brokenpackage/metadata.json`

- **Purpose**: Test fixture metadata for a deliberately invalid/broken wallpaper package in Plasma Workspace autotests.
- **Important symbols/configuration**:
  - `KPlugin.Id: "Next"`: plugin identifier used by loader/test logic.
  - `KPlugin.Name: "Broken Wallpaper (For test purpose, don't translate!)"`: explicit test-only label; translation intentionally discouraged.
  - `KPlugin.License: "CC-BY-SA-4.0"`: declared content license.
  - `KPlugin.Authors`: single author entry (`Ken Vermette`, email included inline in `Email` string).
- **Dependencies**: Relies on KDE plugin metadata schema expectations under `KPlugin`; consumed by wallpaper/plugin discovery or validation code in tests.
- **Integration role**: Lives under `autotests/testdata/.../brokenpackage`, so it likely drives negative-path tests (e.g., malformed package handling, rejection/fallback behavior).
- **Risks/edge cases**:
  - `Email` field includes both name and email (`"Ken Vermette <...>"`) instead of plain email, which may intentionally violate stricter parsers.
  - Minimal metadata may omit fields required by production packages; tests must ensure failures are expected, not accidental regressions.
- **Study notes**:
  - Verify which test asserts this package is “broken” and why (schema violation vs missing companion files).
  - Cross-check against a known-good wallpaper `metadata.json` in adjacent testdata to isolate intentional deltas.

