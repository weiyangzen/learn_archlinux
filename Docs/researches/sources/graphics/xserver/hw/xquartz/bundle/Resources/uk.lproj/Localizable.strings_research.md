# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/uk.lproj/Localizable.strings

Source group: `group-022478-79fcf637dee5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/xserver/hw/xquartz/bundle/Resources/uk.lproj/Localizable.strings`

- **Purpose**: Ukrainian (`uk.lproj`) localization table for XQuartz UI strings, mainly confirmation dialogs, menu items, and button labels.
- **Important symbols/configuration**:
  - Standard `.strings` key/value pairs where keys are English source text (e.g., `"Do you really want to quit X11?"`, `"Allow"`, `"Cancel"`, `"Terminal"`).
  - Includes long operational prompts (quit behavior, RandR display mode switching, `.xinitrc` startup warning).
  - Contains a special token sequence in one string (`#%#...A`) that appears to be a runtime-substituted shortcut/accelerator placeholder.
- **Dependencies**:
  - Apple/Xcode localization loading (`NSLocalizedString`/bundle resource lookup) for `uk` locale.
  - Correct text encoding support for `.strings` parsing (content appears UTF-16 with BOM; rendered excerpt shows NUL-separated/mojibake-like view).
- **Integration role**:
  - Supplies localized runtime text for XQuartz dialogs and menu UI when locale resolves to Ukrainian.
  - Works alongside other `*.lproj/Localizable.strings` files and `locversion.plist` compatibility metadata.
- **Risks**:
  - **Encoding fragility**: If edited/saved with wrong encoding, parser or displayed glyphs can break.
  - **Placeholder integrity**: Any accidental change to token-like sequences (e.g., `#%#...A`) may break formatted runtime text.
  - **Translation drift**: Long warning strings are easy to desynchronize from source English semantics.
- **Study notes**:
  - Treat as encoding-sensitive resource; verify with tooling that preserves UTF-16/BOM where expected.
  - Compare key set against base locale to detect missing/extra keys.
  - Validate placeholder/token parity against source language entries.

## FILE: `sources/graphics/xserver/hw/xquartz/bundle/Resources/uk.lproj/locversion.plist`

- **Purpose**: Locale metadata manifest for the Ukrainian localization bundle.
- **Important symbols/configuration**:
  - `LprojLocale = uk`
  - `LprojVersion = 106.5`
  - `LprojCompatibleVersion = 106.5`
  - `LprojRevisionLevel = 1`
- **Dependencies**:
  - Consumed by XQuartz/Apple bundle localization/version compatibility logic.
- **Integration role**:
  - Declares the version/compatibility contract of `uk.lproj` resources relative to the app’s expected localization revision.
- **Risks**:
  - Version mismatch with app/base localization can cause stale or incompatible locale resource selection/validation.
  - Manual edits without coordinated update policy can make revision tracking unreliable.
- **Study notes**:
  - Keep `LprojVersion` and `LprojCompatibleVersion` aligned with project localization release process.
  - Cross-check against other locale `locversion.plist` files for consistency.

