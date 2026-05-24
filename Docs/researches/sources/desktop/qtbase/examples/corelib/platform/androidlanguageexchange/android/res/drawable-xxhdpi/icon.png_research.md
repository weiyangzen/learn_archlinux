# Research: sources/desktop/qtbase/examples/corelib/platform/androidlanguageexchange/android/res/drawable-xxhdpi/icon.png

Source group: `group-013451-ee2b89ff9b70`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/examples/corelib/platform/androidlanguageexchange/android/res/drawable-xxhdpi/icon.png`

- **Purpose**
  - Raster image asset for the Android packaging of the Qt example `androidlanguageexchange`.
  - Located under `res/drawable-xxhdpi`, so it is intended for **extra-extra-high density** devices in Android’s resource selection system.

- **Important symbols / configuration**
  - No code symbols (binary PNG asset).
  - Key configuration is path- and qualifier-based:
    - `android/res/`
    - `drawable-xxhdpi/`
    - filename `icon.png`
  - Android tools expose it as a generated resource ID (typically `R.drawable.icon`) if referenced.

- **Dependencies**
  - Android resource compiler (`aapt2`) and Gradle/Android build pipeline.
  - Any app manifest/layout/code references that point to this drawable name.
  - Sibling density folders (`drawable-mdpi`, `hdpi`, `xhdpi`, etc.) are usually expected for scaling consistency, though not shown here.

- **Integration role**
  - Acts as a packaged visual asset selected at runtime by Android based on device density.
  - In a Qt-for-Android example, this typically contributes to app icon/branding or example UI imagery during APK/AAB build.

- **Risks**
  - If this is the only density variant, Android may scale from this source on other densities, causing blur or memory overhead.
  - `drawable-*` is not the modern launcher-icon path (`mipmap-*`) for app launcher icons; mismatch can cause inconsistent launcher rendering depending on project setup.
  - Binary asset changes are hard to review in diffs; accidental replacement/compression artifacts are easy to miss.
  - Potential duplication/conflict if another `icon` resource exists in a different qualifier folder with unexpected precedence.

- **Study notes**
  - Treat this file as **resource data**, not logic.
  - For full traceability, next check should be:
    - Android manifest icon references.
    - Any Java/Kotlin/Qt Android glue code referencing `R.drawable.icon`.
    - Presence/absence of other density-specific `icon.png` variants.

