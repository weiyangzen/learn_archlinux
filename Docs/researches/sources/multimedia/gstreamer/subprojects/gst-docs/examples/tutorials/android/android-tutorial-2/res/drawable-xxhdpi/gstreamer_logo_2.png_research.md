# Research: sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-2/res/drawable-xxhdpi/gstreamer_logo_2.png

Source group: `group-023809-ef7db53a34ff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-2/res/drawable-xxhdpi/gstreamer_logo_2.png`

**Purpose**
- Raster app icon asset for the Android Tutorial 2 sample, specifically the `xxhdpi` density bucket.
- Used by the app launcher/icon via manifest resource reference.

**Important symbols/configuration**
- Resource name: `gstreamer_logo_2` (resolved as `@drawable/gstreamer_logo_2`).
- Format/properties: PNG, RGBA, non-interlaced, `144x144` px (matches `xxhdpi` launcher-icon scaling pattern in this project).

**Dependencies**
- Android resource system (aapt/aapt2 resource packaging and density selection).
- Referenced from manifest: `android:icon="@drawable/gstreamer_logo_2"` in `AndroidManifest.xml:7`.

**Integration role**
- Participates in a full density set present in this tutorial (`ldpi/mdpi/hdpi/xhdpi/xxhdpi/xxxhdpi`), enabling device-appropriate icon selection.
- UI/runtime code does not need direct handling; integration is declarative through resources + manifest.

**Risks**
- Legacy icon pipeline: this sample uses `@drawable` launcher icons and predates adaptive icon requirements/recommendations on newer Android versions.
- If one density variant is edited inconsistently, visual mismatch across devices is likely.
- Binary asset diffs are opaque in code review; accidental corruption/regression is harder to detect without image checks.

**Study notes**
- Dimension ladder in this repo is consistent: `36, 48, 72, 96, 144, 192` px (`ldpi`→`xxxhdpi`), so `xxhdpi=144` is correct.
- Embedded PNG metadata indicates Inkscape-origin tooling (`tEXtSoftware`), useful if regeneration/edit provenance matters.

