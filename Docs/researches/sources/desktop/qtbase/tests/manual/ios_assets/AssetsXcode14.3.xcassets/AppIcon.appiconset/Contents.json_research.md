# Research: sources/desktop/qtbase/tests/manual/ios_assets/AssetsXcode14.3.xcassets/AppIcon.appiconset/Contents.json

Source group: `group-017208-e4dbe892f02a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/manual/ios_assets/AssetsXcode14.3.xcassets/AppIcon.appiconset/AppIcon1024x1024.png`

- **Purpose**: Raster source image for the app icon set used by the Qt manual iOS assets test fixture (`Xcode14.3` asset catalog layout).
- **Important symbols/config**:
  - PNG signature present.
  - `IHDR` indicates a square **1024x1024** image (matches the filename and JSON reference).
- **Dependencies**:
  - Consumed by Apple asset-catalog tooling (`actool` via Xcode build pipeline).
  - Linked from sibling `Contents.json`.
- **Integration role**:
  - Provides the concrete bitmap payload for the app icon catalog entry.
  - Acts as test data for Qt’s iOS/Xcode asset handling rather than runtime logic.
- **Risks**:
  - Binary asset is opaque in code review (hard to diff/inspect visually in plain text workflows).
  - Any corruption/accidental re-encoding can break icon compilation or produce quality regressions.
  - Large binary churn can add noisy history.
- **Study notes**:
  - Treat this as fixture data; validate changes with iOS/Xcode asset build steps, not just textual diff.
  - If auditing, verify dimensions/format and that `Contents.json` still references the exact filename.

---

### FILE: `sources/desktop/qtbase/tests/manual/ios_assets/AssetsXcode14.3.xcassets/AppIcon.appiconset/Contents.json`

- **Purpose**: Asset catalog manifest describing the `AppIcon.appiconset` slots for iOS/universal idiom and metadata for Xcode.
- **Important symbols/config**:
  - Top-level keys: `images`, `info`.
  - `info.author: "xcode"`, `info.version: 1` (standard catalog metadata).
  - `images` enumerates many required icon size/scale slots (`20`, `29`, `38`, `40`, `60`, `64`, `68`, `76`, `83.5` with `2x/3x` where applicable).
  - Only one explicit file binding:
    - `filename: "AppIcon1024x1024.png"` for `size: "1024x1024"`.
- **Dependencies**:
  - Parsed by Xcode/Apple asset tooling.
  - Depends on presence of `AppIcon1024x1024.png` in same directory.
- **Integration role**:
  - Declares expected icon variants for the test catalog and connects at least the 1024 asset to a real file.
  - Serves as compatibility fixture for Qt manual testing of iOS asset packaging behavior.
- **Risks**:
  - Missing `filename` fields for non-1024 entries may be intentional for this fixture, but can fail strict toolchains if assumptions change.
  - Size/scale matrix drift vs. Xcode expectations can break build-time asset validation.
  - Manual edits are error-prone (stringly-typed schema, no comments).
- **Study notes**:
  - Keep manifest and physical files synchronized.
  - When updating for newer Xcode behavior, re-run asset compilation checks to confirm slot requirements remain accepted.


