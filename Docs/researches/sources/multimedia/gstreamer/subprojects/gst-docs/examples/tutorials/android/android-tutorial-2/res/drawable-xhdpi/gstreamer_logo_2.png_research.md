# Research: sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-2/res/drawable-xhdpi/gstreamer_logo_2.png

Source group: `group-023808-372b4d6a800d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-2/res/drawable-xhdpi/gstreamer_logo_2.png`

**Purpose**
- Density-specific Android launcher icon asset for tutorial app 2 (`xhdpi` bucket).
- Used by app manifest icon reference (`@drawable/gstreamer_logo_2`).

**Important symbols/configuration**
- Resource name key: `gstreamer_logo_2` (drawable lookup key shared across density folders).
- Format/metadata from file header:
  - PNG, RGBA, 8-bit, non-interlaced.
  - Dimensions: `96x96` (expected `xhdpi` launcher size baseline in this legacy layout style).
  - Embedded software text chunk indicates Inkscape origin (`tEXt Software=www.inkscape.org`).

**Dependencies**
- Android resource system (`res/drawable-*dpi/`) chooses this file when device density maps to `xhdpi`.
- Manifest dependency:
  - `AndroidManifest.xml` line 7 sets `android:icon="@drawable/gstreamer_logo_2"`.

**Integration role**
- Part of a complete density set present in this project:
  - `ldpi 36x36`, `mdpi 48x48`, `hdpi 72x72`, `xhdpi 96x96`, `xxhdpi 144x144`, `xxxhdpi 192x192`.
- This file specifically serves visual fidelity on `xhdpi` devices while keeping one logical drawable identifier across all densities.

**Risks**
- Any rename/removal of this file without matching manifest/resource updates breaks drawable resolution at build/runtime.
- If this density variant diverges stylistically from sibling densities, icon appearance can be inconsistent across devices.
- Legacy raster-only icon pipeline (no adaptive icon XML in this path) may look dated on modern Android launchers.

**Study notes**
- For source research, treat this as static branding/resource infrastructure, not executable logic.
- Cross-check all density siblings when auditing icon changes; this file alone is only one variant in a coordinated set.

