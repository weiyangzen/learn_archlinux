# Research: sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-3/res/drawable-xhdpi/gstreamer_logo_3.png

Source group: `group-023819-4bb7e6886c44`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-3/res/drawable-xhdpi/gstreamer_logo_3.png`

**Purpose**
- Launcher/app icon raster asset for Android tutorial 3, specifically the `xhdpi` density bucket.
- Selected via resource name `@drawable/gstreamer_logo_3` in manifest.

**Important symbols/configuration**
- File type: PNG, RGBA, non-interlaced.
- Dimensions: `96x96` (matches Android legacy launcher-icon sizing for `xhdpi`).
- Size: ~`2821` bytes.
- Embedded metadata indicates authoring/export tool: `tEXt Software=www.inkscape.org`.

**Dependencies**
- Android resource qualifier system (`res/drawable-xhdpi/`).
- Name-coupled with parallel density variants:
  - `ldpi 36x36`, `mdpi 48x48`, `hdpi 72x72`, `xhdpi 96x96`, `xxhdpi 144x144`, `xxxhdpi 192x192`.

**Integration role**
- Bound in manifest at [AndroidManifest.xml](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-3/AndroidManifest.xml:8) through:
  - `android:icon="@drawable/gstreamer_logo_3"`
- At runtime/build time, Android resolves the best-density file; this file is the chosen asset on `xhdpi` devices.

**Risks**
- Legacy icon pipeline: `android:icon` only; no adaptive icon (`mipmap-anydpi-v26`) support for modern Android, so presentation may be dated on newer launchers.
- Manual per-density raster set can drift (style/edge quality inconsistencies) if one bucket is edited independently.
- PNG binary assets are hard to diff in reviews; accidental visual regressions can slip through.

**Study notes**
- This file is a static branding/resource artifact, not code-bearing logic.
- For modernization studies, compare this legacy drawable-based icon approach to adaptive icon XML + foreground/background layers.

