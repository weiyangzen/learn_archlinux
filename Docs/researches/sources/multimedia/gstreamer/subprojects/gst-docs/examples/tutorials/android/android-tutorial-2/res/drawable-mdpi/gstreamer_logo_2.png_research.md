# Research: sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-2/res/drawable-mdpi/gstreamer_logo_2.png

Source group: `group-023807-4e1fb06f4a4d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-2/res/drawable-mdpi/gstreamer_logo_2.png`

- **Purpose**
  - Raster launcher/app icon asset for Android tutorial 2.
  - This `mdpi` variant is the baseline density-specific icon (48x48).

- **Important symbols/configuration**
  - Resource name: `gstreamer_logo_2` (resolved by Android resource system from filename).
  - Format/properties: PNG, RGBA, 8-bit, non-interlaced, `48x48`.
  - Manifest binding:
    - `AndroidManifest.xml` uses `android:icon="@drawable/gstreamer_logo_2"`.

- **Dependencies**
  - Consumed by Android build/resource packaging (`aapt`/Gradle Android tooling).
  - Depends on parallel density variants existing under:
    - `drawable-ldpi` `36x36`
    - `drawable-mdpi` `48x48`
    - `drawable-hdpi` `72x72`
    - `drawable-xhdpi` `96x96`
    - `drawable-xxhdpi` `144x144`
    - `drawable-xxxhdpi` `192x192`

- **Integration role**
  - Part of app identity/launcher presentation for tutorial app.
  - Android selects this specific file on `mdpi` devices; other buckets serve other DPIs.

- **Risks**
  - Name/path mismatch breaks manifest icon resolution at build time.
  - Inconsistent updates across density buckets can cause visual quality regressions on specific devices.
  - Legacy PNG-only launcher icon approach may not match modern adaptive icon expectations on newer Android UX, though acceptable for tutorial/demo context.

- **Study notes**
  - The density dimensions follow expected Android scaling ratios from mdpi baseline.
  - This artifact is static branding/UI resource; no runtime logic coupling beyond resource lookup and manifest reference.

