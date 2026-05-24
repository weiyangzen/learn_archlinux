# Research: sources/desktop/qtbase/examples/corelib/platform/androidlanguageexchange/android/res/drawable-ldpi/icon.png

Source group: `group-013448-155cc39386c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/examples/corelib/platform/androidlanguageexchange/android/res/drawable-ldpi/icon.png`

**Purpose**
- Android drawable asset for the `androidlanguageexchange` Qt example.
- Likely used as an app/icon image in the Android resource set.

**Important symbols / configuration**
- Path qualifier: `res/drawable-ldpi/` means this is the **low-density** variant selected by Android’s resource resolver.
- Filename key: `icon.png` (resource name becomes `@drawable/icon`).
- PNG header indicates a 32-bit RGBA image; IHDR width/height bytes suggest **36×36 px**, consistent with ldpi-era icon sizing.

**Dependencies**
- Android resource packaging (`aapt2` / Gradle Android build pipeline).
- Any manifest/layout/code references to `@drawable/icon`.
- Qt example’s Android packaging step that includes `android/res/**`.

**Integration role**
- Participates in density-specific resource fallback/selection at runtime.
- Works with same-named assets in other density folders (if present) to avoid scaling artifacts.

**Risks**
- If other density variants are missing/mismatched, Android may upscale/downscale and reduce visual quality.
- Binary asset diffs are opaque in code review; accidental replacement is harder to detect.
- Legacy PNG icon pipeline may not align with modern adaptive icon expectations on newer Android launchers.

**Study notes**
- Verify whether parallel files exist (`drawable-mdpi`, `-hdpi`, etc.) with same basename.
- Check where `@drawable/icon` is referenced (manifest/app icon config).
- If modernizing, evaluate adaptive icon support while keeping this example’s historical constraints intact.

