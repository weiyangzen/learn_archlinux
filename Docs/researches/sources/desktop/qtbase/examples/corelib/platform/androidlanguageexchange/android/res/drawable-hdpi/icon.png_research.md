# Research: sources/desktop/qtbase/examples/corelib/platform/androidlanguageexchange/android/res/drawable-hdpi/icon.png

Source group: `group-013447-90d389a8af69`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/examples/corelib/platform/androidlanguageexchange/android/res/drawable-hdpi/icon.png`

**Purpose**
- Android launcher/resource icon bitmap for the Qt `androidlanguageexchange` example at `hdpi` density.
- Provides the drawable selected by Android resource qualifiers when running on `hdpi` devices.

**Important symbols/configuration**
- Resource path and qualifier are the key “configuration”: `res/drawable-hdpi/icon.png`.
- Concrete image properties (from file metadata): PNG, `72x72`, `8-bit RGBA`, non-interlaced.
- Naming convention (`icon.png`) must stay aligned with other density buckets and any Android manifest/resource references.

**Dependencies**
- Depends on Android resource resolution rules for density-specific `drawable-*dpi` folders.
- Depends on sibling assets existing for other densities to avoid runtime scaling fallback/blurriness.

**Integration role**
- Part of a complete icon density set in this example:
  - `ldpi 36x36`, `mdpi 48x48`, `hdpi 72x72`, `xhdpi 96x96`, `xxhdpi 144x144`, `xxxhdpi 192x192`.
- This size progression is internally consistent (1.5x mdpi for hdpi), indicating it is intended as a standard legacy launcher icon pipeline for this sample app.

**Risks**
- If this file is edited independently (without regenerating other densities), visual inconsistency across devices is likely.
- Incorrect alpha handling or color-profile changes can produce halo/fringing on Android launchers.
- Using only bitmap density buckets (no adaptive icon layers) may look dated on newer Android launchers, though acceptable for a Qt example.

**Study notes**
- Treat this as generated design output, not hand-edited source; if changed, regenerate the full density set together.
- Verify manifest/resource reference still targets `@drawable/icon` naming expected by this folder layout.
- For modernization studies, compare this legacy drawable set against adaptive icon (`mipmap-anydpi-v26`) approaches, but do not assume such files exist in this example without further evidence.

