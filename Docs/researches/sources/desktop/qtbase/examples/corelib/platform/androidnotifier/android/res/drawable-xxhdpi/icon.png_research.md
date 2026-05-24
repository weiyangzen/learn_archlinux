# Research: sources/desktop/qtbase/examples/corelib/platform/androidnotifier/android/res/drawable-xxhdpi/icon.png

Source group: `group-013462-01fe2c4fc772`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/examples/corelib/platform/androidnotifier/android/res/drawable-xxhdpi/icon.png`

- **Purpose**: Static Android drawable asset for the Qt `androidnotifier` example; likely used as app/notification icon for **xxhdpi** devices.
- **Important symbols/config**:
  - File location encodes Android resource qualifier: `drawable-xxhdpi` (density-specific resource bucket).
  - PNG header indicates standard raster icon format (8-bit RGBA PNG; dimensions appear to be square, likely `128x128` based on header bytes).
  - No code symbols/functions; this is purely a packaged binary resource.
- **Dependencies**:
  - Android resource resolution (`R.drawable.icon` / `@drawable/icon` style references).
  - Qt Android packaging pipeline that includes files under `android/res/...`.
- **Integration role**:
  - UI identity asset loaded by Android at runtime/build-time via resource lookup.
  - Works with other density buckets (if present) to support multiple screen densities.
- **Risks / maintenance concerns**:
  - Binary asset is not human-diffable; change review is weak without image preview tooling.
  - If only this density exists, scaling on non-xxhdpi devices may reduce visual quality.
  - Potential mismatch with modern Android adaptive icon expectations (if app targets newer launcher behaviors).
- **Study notes**:
  - Verify where it is referenced (manifest, notification builder, or Qt Java glue) before replacement.
  - Prefer editing from a source master asset (vector/high-res) and regenerating all density variants consistently.
  - Keep naming/path stable unless corresponding references are updated.

