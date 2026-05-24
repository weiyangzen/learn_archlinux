# Research: sources/desktop/qtbase/src/harmonyos/templates/entry/src/main/resources/base/media/layered_image.json

Source group: `group-014431-4eb7a0330555`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/harmonyos/templates/entry/src/main/resources/base/media/background.png`

- **Purpose**: Background layer for a HarmonyOS layered launcher icon in the Qt `qtbase` HarmonyOS entry template.
- **Important symbols/config**:
  - PNG header present (`IHDR`/`IDAT`/`IEND`).
  - `IHDR` indicates a **square 288x288** image, **8-bit indexed color** (`color type 3`) with a palette (`PLTE`).
- **Dependencies**:
  - Referenced indirectly by [`layered_image.json`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/harmonyos/templates/entry/src/main/resources/base/media/layered_image.json) as `"$media:background"`.
  - Consumed by HarmonyOS resource packaging/runtime media resolver.
- **Integration role**: Provides the base visual layer under foreground overlay for adaptive/layered icon rendering.
- **Risks**:
  - Indexed palette asset can band or shift if edited/exported incorrectly.
  - If dimensions differ from foreground layer, compositing artifacts occur.
  - Binary file is hard to review in diffs; corruption is easy to miss.
- **Study notes**:
  - Validate with `pngcheck`/`identify` during template QA.
  - Keep exports deterministic (same palette/size) to reduce noisy binary diffs.

## `sources/desktop/qtbase/src/harmonyos/templates/entry/src/main/resources/base/media/foreground.png`

- **Purpose**: Foreground overlay layer for HarmonyOS layered icon composition.
- **Important symbols/config**:
  - PNG structure valid (`IHDR`/`IDAT`/`IEND` visible).
  - `IHDR` indicates **288x288**, **8-bit RGBA** (`color type 6`), suitable for transparency/mask-like overlay.
- **Dependencies**:
  - Referenced by [`layered_image.json`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/harmonyos/templates/entry/src/main/resources/base/media/layered_image.json) as `"$media:foreground"`.
- **Integration role**: Drawn above background at runtime to produce final adaptive icon appearance.
- **Risks**:
  - Alpha premultiplication/export mistakes can create halos/fringing.
  - Must stay geometrically aligned with background (same canvas/anchor assumptions).
- **Study notes**:
  - Test rendered icon on multiple launcher backgrounds/themes.
  - Keep transparent padding intentional and documented for future designers.

## `sources/desktop/qtbase/src/harmonyos/templates/entry/src/main/resources/base/media/layered_image.json`

- **Purpose**: Resource descriptor wiring icon layers for HarmonyOS.
- **Important symbols/config**:
  - Top-level key: `"layered-image"`.
  - Maps:
    - `"background": "$media:background"`
    - `"foreground": "$media:foreground"`
- **Dependencies**:
  - Depends on media resources named `background` and `foreground` in same resource domain.
  - Depends on HarmonyOS `$media:` resource reference semantics.
- **Integration role**: Declarative bridge between PNG assets and system icon compositor.
- **Risks**:
  - Name mismatch (`$media:*` vs actual filenames/resource names) will break icon composition.
  - Schema drift across HarmonyOS versions could invalidate format if not tracked.
- **Study notes**:
  - Validate with HarmonyOS resource tooling in CI if possible.
  - Keep this file and layer assets versioned together to avoid partial updates.

## `sources/desktop/qtbase/src/harmonyos/templates/entry/src/main/resources/base/media/startIcon.png`

- **Purpose**: Standalone app start/launcher icon asset used alongside (or as fallback to) layered icon resources.
- **Important symbols/config**:
  - PNG binary with `IHDR`/`IDAT`/`IEND`.
  - `IHDR` shows a **square RGBA** icon (`color type 6`); exact edge length is encoded but not reliably human-readable from this dump.
- **Dependencies**:
  - Consumed by HarmonyOS app resource pipeline and launcher/icon metadata references.
- **Integration role**: Provides direct icon image where layered composition is not used or not supported by a target path.
- **Risks**:
  - If visual style diverges from layered icon result, branding inconsistency appears across surfaces.
  - Large/complex PNG can increase package size.
  - Binary-only review makes accidental degradation hard to catch.
- **Study notes**:
  - Compare rendered output of `startIcon.png` vs `background+foreground` composition.
  - Enforce export checklist: dimensions, alpha, color profile stripping, compression level.

