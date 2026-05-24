# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/Italian.lproj/Localizable.strings

Source group: `group-022432-d4f2911c9157`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/hw/xquartz/bundle/Resources/Italian.lproj/Localizable.strings`

- **Purpose**: Italian (`it`) localization table for XQuartz UI strings, mapping canonical English keys to Italian user-facing text.
- **Important symbols/configuration**:
  - Key-value localization pairs such as quit confirmation, RandR mode prompts, button labels (`Allow`, `Always Allow`, `Cancel`, `Quit`, `Yes/No`), `Terminal`, and update menu text.
  - Keys are full English phrases (not symbolic IDs), so exact source-string matching is required.
  - Contains placeholder-like token in RandR text (`#%#A`) that appears to represent a keyboard shortcut marker.
- **Dependencies**:
  - Apple/Foundation localization loader for `.lproj` bundles and `.strings` format.
  - XQuartz UI code that calls localized lookups using these exact English keys.
- **Integration role**:
  - Provides Italian text for dialogs/menus in XQuartz runtime on macOS when locale resolves to `it`.
  - Works in tandem with sibling locale resources and locale metadata (`locversion.plist`).
- **Risks**:
  - Encoding appears UTF-16 with visible null bytes in this view; tooling that assumes UTF-8 may corrupt file.
  - Any change to English source keys in code breaks lookup silently.
  - Placeholder token handling (`#%#A`) is fragile; mistranslation or malformed control chars can break shortcut rendering.
  - A few strings show mojibake-like characters in this dump (`S�`, `modalit�`, `ripristiner�`), suggesting potential display/encoding mismatch during extraction.
- **Study notes**:
  - Verify actual on-disk encoding before editing.
  - Cross-check shortcut token conventions against other locale files and base `Localizable.strings`.
  - Confirm whether untranslated/legacy phrases (`X11` naming, update menu spacing) are intentionally preserved.

## `sources/graphics/xserver/hw/xquartz/bundle/Resources/Italian.lproj/locversion.plist`

- **Purpose**: Locale metadata/version manifest for the Italian `.lproj` bundle.
- **Important symbols/configuration**:
  - `LprojLocale = it`
  - `LprojVersion = 106.3`
  - `LprojCompatibleVersion = 106.3`
  - `LprojRevisionLevel = 1`
- **Dependencies**:
  - Consumed by XQuartz/macOS bundle localization/version management logic.
  - Coupled to release/localization pipeline expectations for matching version numbers.
- **Integration role**:
  - Declares Italian localization identity and compatibility level so the bundle can be validated/selected with other localized assets.
- **Risks**:
  - Version drift between `locversion.plist` and actual string resources can cause packaging/compatibility ambiguity.
  - Manual edits to locale code or version keys may break localization update tooling.
- **Study notes**:
  - Compare these values with other `*.lproj/locversion.plist` files to confirm consistency policy.
  - Track whether `LprojCompatibleVersion` must match app/XQuartz build version or locale pack versioning scheme.

