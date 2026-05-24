# Research: sources/desktop/qtbase/examples/corelib/platform/androidlanguageexchange/android/res/drawable-xxxhdpi/icon.png

Source group: `group-013452-48aba3371788`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/examples/corelib/platform/androidlanguageexchange/android/res/drawable-xxxhdpi/icon.png`

- **Purpose**: High-density (`xxxhdpi`) launcher icon asset for the Android packaging of the `androidlanguageexchange` Qt example.
- **Important symbols/configuration**:
  - No code symbols inside this file (binary PNG asset).
  - Referenced indirectly by CMake target property `QT_ANDROID_APP_ICON "@drawable/icon"` in `CMakeLists.txt`, which resolves to density-specific `res/drawable-*dpi/icon.png`.
- **Verified artifact details**:
  - Format: PNG, RGBA, non-interlaced.
  - Dimensions: `192x192`.
  - Size: `12866` bytes.
  - SHA-256: `12cd7b56a821f07196b96d9be6bf9de5a3369620b80385a4fbcfce68098f994a`.
- **Dependencies**:
  - Android resource qualifier resolution (`drawable-xxxhdpi` selection on very high-density screens).
  - Qt Android deployment flow via `QT_ANDROID_PACKAGE_SOURCE_DIR` and app icon property mapping.
  - Sibling density variants in the same module (`ldpi` through `xxhdpi`) for fallback/device coverage.
- **Integration role**:
  - Packaged into the APK/AAB as one member of the icon density set.
  - Provides crisp icon rendering on `xxxhdpi` devices while sharing logical resource name `@drawable/icon`.
- **Risks**:
  - Binary asset changes are hard to review in diffs; accidental visual regressions can slip through.
  - Inconsistency across density variants can cause branding/quality mismatch on different devices.
  - If missing or misnamed, Android may fall back to other densities, reducing visual quality.
- **Study notes**:
  - Treat this file as part of a coordinated density family, not an isolated asset.
  - When updating, validate all `drawable-*dpi/icon.png` siblings together and smoke-test on multiple DPI profiles.

