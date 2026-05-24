# Research: sources/desktop/qtbase/examples/corelib/platform/androidnotifier/android/res/drawable-hdpi/icon.png

Source group: `group-013458-3cfc707c91c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/examples/corelib/platform/androidnotifier/android/res/drawable-hdpi/icon.png`

**Purpose**
- Launcher/app icon raster asset for the Android notifier example.
- Selected by Android resource qualifiers for `hdpi` devices.

**Important symbols/configuration**
- Resource name: `@drawable/icon` (resolved by Android resource system).
- Density bucket path: `res/drawable-hdpi/`.
- Image metadata: PNG, `72x72`, `8-bit RGBA`, non-interlaced.
- Manifest integration: `AndroidManifest.xml` sets `android:icon="@drawable/icon"`.

**Dependencies**
- Android resource packaging (`aapt/aapt2`) and qualifier matching at build/runtime.
- Sibling density-specific variants in:
  - `drawable-ldpi` `36x36`
  - `drawable-mdpi` `48x48`
  - `drawable-hdpi` `72x72`
  - `drawable-xhdpi` `96x96`
  - `drawable-xxhdpi` `144x144`
  - `drawable-xxxhdpi` `192x192`

**Integration role**
- Provides the app icon consumed by launcher/system UI for this Qt Android example.
- Complements Java notification logic (`NotificationClient.java`) by branding the packaged app, though notification small-icon usage is configured in Java separately.

**Risks**
- Uses legacy `drawable-*dpi` bitmap launcher icon flow; modern Android often prefers adaptive icons (`mipmap-*` + foreground/background layers).
- If any density variant diverges stylistically, UX inconsistency appears across devices.
- RGBA with transparency may render differently against OEM launchers/background treatments.

**Study notes**
- Size progression across buckets is consistent with expected density scaling (36/48/72/96/144/192), indicating correct asset family structure.
- For migration/hardening research, inspect whether this example intentionally stays legacy for simplicity or should be updated to adaptive icon conventions.

