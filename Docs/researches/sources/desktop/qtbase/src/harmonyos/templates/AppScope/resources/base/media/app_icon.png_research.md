# Research: sources/desktop/qtbase/src/harmonyos/templates/AppScope/resources/base/media/app_icon.png

Source group: `group-014418-f60413c705e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/harmonyos/templates/AppScope/resources/base/media/app_icon.png`

- **Purpose**
  - Binary PNG asset used as the default application icon in the HarmonyOS `AppScope` template under QtBase.
  - Intended as a packaged media resource, not source code.

- **Important symbols / configuration observed**
  - PNG signature present (`IHDR`, `IDAT`, `IEND` chunks).
  - `IHDR` indicates **41×41 px** image, **8-bit RGBA** (color type 6).
  - Contains `gAMA` chunk (gamma metadata) and `eXIf` chunk (embedded EXIF metadata).

- **Dependencies**
  - Consumed by HarmonyOS template/resource packaging pipeline (template copier/bundler).
  - Runtime dependency is platform icon rendering (launcher/system UI) rather than Qt logic in this file itself.

- **Integration role**
  - Lives in template path: `.../templates/AppScope/resources/base/media/`, so it is part of scaffolded app resources for generated HarmonyOS projects.
  - Likely referenced indirectly by HarmonyOS app/resource manifest conventions (not visible in this chunk).

- **Risks**
  - Binary corruption or accidental text-mode edits will break icon decoding.
  - Small fixed resolution (41×41) may scale poorly on high-density displays if no higher-resolution variants exist.
  - Embedded EXIF/gamma metadata can introduce inconsistent rendering across toolchains if normalization is not enforced.
  - License/provenance of the icon asset should be verified before redistribution.

- **Study notes**
  - No callable symbols, APIs, or code paths to trace here.
  - Follow-up should inspect adjacent manifest/resource mapping files in the same template to confirm exact reference keys and fallback icon behavior.

