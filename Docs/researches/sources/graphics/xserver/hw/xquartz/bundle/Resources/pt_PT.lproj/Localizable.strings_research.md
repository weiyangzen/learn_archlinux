# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/pt_PT.lproj/Localizable.strings

Source group: `group-022464-1e033410fa15`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/xserver/hw/xquartz/bundle/Resources/pt_PT.lproj/Localizable.strings`

- **Purpose**: Portuguese (Portugal) localization table for XQuartz UI strings (`pt_PT`), mapping English source keys to translated user-facing text.
- **Important symbols/config**:
  - Key dialog strings for quitting X11, RandR mode switch, startup `.xinitrc` warning, and common buttons (`Allow`, `Always Allow`, `Cancel`, `Quit`, `Yes/No`, `Terminal`).
  - Contains a menu label translation for update checking (`"Check for X11 Updates..."`).
  - Includes a special embedded token in RandR text (`#%#...A`) that appears to represent a keyboard shortcut placeholder.
- **Dependencies**:
  - Loaded via Apple bundle localization mechanism (`*.lproj/Localizable.strings`).
  - Runtime depends on exact key matching with source code English keys.
  - Encoding-sensitive: content appears to be UTF-16 with null-separated characters.
- **Integration role**:
  - Provides locale-specific text for prompts/menus in XQuartz bundle resources.
  - Paired with locale metadata in `locversion.plist`.
- **Risks**:
  - The excerpt shows mojibake/replacement characters (`�`), suggesting potential encoding/viewing issues; accidental re-save in wrong encoding could break strings.
  - Placeholder-like shortcut token in RandR dialog is fragile; mistranslation or corruption can break formatted runtime text.
  - Minor punctuation/ellipsis consistency risk in menu strings.
- **Study notes**:
  - Verify file encoding before edits (`UTF-16` vs `UTF-8` conversion handling).
  - Cross-check translated keys against base `Localizable.strings` for missing/obsolete entries.
  - Validate special format/shortcut tokens are preserved exactly.

### FILE: `sources/graphics/xserver/hw/xquartz/bundle/Resources/pt_PT.lproj/locversion.plist`

- **Purpose**: Locale pack metadata/version descriptor for `pt_PT` resources.
- **Important symbols/config**:
  - `LprojLocale = pt_PT`
  - `LprojVersion = 106.3`
  - `LprojCompatibleVersion = 106.3`
  - `LprojRevisionLevel = 1`
- **Dependencies**:
  - Consumed by XQuartz/packaging tooling that tracks localization compatibility and revision state.
  - Must remain consistent with corresponding localized resource set.
- **Integration role**:
  - Declares that this locale bundle revision targets version `106.3`, enabling compatibility checks during build/distribution/runtime resource loading.
- **Risks**:
  - Version drift versus actual source/base locale can cause stale or mismatched translations to ship.
  - Manual edits without synchronized release process may desynchronize compatibility metadata.
- **Study notes**:
  - Compare this version tuple against other `*.lproj/locversion.plist` files and the base resource versioning policy.
  - Treat as release metadata: update only with coordinated localization refresh.

