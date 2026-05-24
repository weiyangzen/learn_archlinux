# Research: sources/desktop/qtbase/examples/corelib/platform/androidlanguageexchange/android/res/drawable-xhdpi/icon.png

Source group: `group-013450-a6526d0587fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## File: `sources/desktop/qtbase/examples/corelib/platform/androidlanguageexchange/android/res/drawable-xhdpi/icon.png`

- **Purpose**: Android drawable asset for the Qt `androidlanguageexchange` example app; by path/location, this is the `xhdpi` launcher/icon resource variant.
- **Important symbols/configuration**: PNG signature and `IHDR` indicate a raster image of **96x96 px**, **8-bit RGBA** (color type 6), which matches common `xhdpi` icon sizing conventions.
- **Dependencies**: Android resource system (`res/drawable-xhdpi/` qualifier selection by device density); packaging via the example’s Android build/deploy pipeline.
- **Integration role**: Static UI/branding asset included in APK resources; selected on `xhdpi` devices (or used as fallback depending on available density buckets).
- **Risks**:
  - Density coverage risk if other buckets (`mdpi/hdpi/xxhdpi/xxxhdpi`) are missing or inconsistent.
  - Potential visual mismatch on modern Android if adaptive icon assets are not provided.
  - Binary asset diffs are opaque in review; accidental replacement/compression changes are hard to audit.
- **Study notes**:
  - Verify corresponding icon resources across all density folders for consistency.
  - Check Android manifest/resource references to confirm this file is still the active icon path.
  - If modernizing, evaluate adaptive icon support and a vector/source-of-truth workflow to reduce per-density drift.

