# Research: sources/desktop/qtbase/examples/corelib/platform/androidnotifier/android/res/drawable-mdpi/icon.png

Source group: `group-013460-6edfbbecfb5a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/examples/corelib/platform/androidnotifier/android/res/drawable-mdpi/icon.png`

**Purpose**
- Android drawable asset for the Qt `androidnotifier` example app.
- Likely used as the app/notification icon resource in the example’s Android packaging.

**Important symbols / configuration**
- PNG signature present (`PNG`).
- `IHDR` shows `0x30 x 0x30` pixels (48x48), `8-bit`, color type `6` (RGBA).
- Located in `res/drawable-mdpi/`, which maps to the Android **mdpi** density bucket.

**Dependencies**
- Consumed by Android resource tooling (`aapt/aapt2`) during APK build.
- Referenced indirectly through generated `R.drawable.*` IDs or manifest/resource XML.

**Integration role**
- Part of the Qt-for-Android example resource tree under `android/res`.
- Provides density-specific raster artwork for mdpi devices; other density folders would typically complement this.

**Risks**
- Only mdpi asset is visible here; missing higher/lower density variants can cause scaling blur or inconsistent rendering.
- Raster icon updates are harder to diff/review in source control compared with vector/XML resources.
- If targeting modern Android launcher requirements, legacy PNG-only icon setups may be insufficient without adaptive icon resources.

**Study notes**
- This is binary data; semantic meaning is primarily from path + PNG header metadata.
- For deeper audit, cross-check resource references in manifest/XML and verify whether `drawable-*` variants or adaptive icon files exist nearby.

