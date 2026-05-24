# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/Japanese.lproj/Localizable.strings

Source group: `group-022434-bf77dcf53792`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/xserver/hw/xquartz/bundle/Resources/Japanese.lproj/Localizable.strings`

- **Purpose**: Japanese localization table for XQuartz UI strings (quit prompts, RandR mode prompts, button labels, startup `.xinitrc` warning, update menu text).
- **Important symbols/config**:
  - Standard `.strings` key/value pairs where keys are English source text.
  - Notable keys include:
    - `"Do you really want to quit X11?"`
    - `"Any open X11 applications will stop immediately..."`
    - `"Enter RandR mode?"`
    - `"Allow"`, `"Always Allow"`, `"Cancel"`, `"Quit"`, `"Yes"`, `"No"`, `"Terminal"`
    - `"window item modifiers"` → `"command"` (not translated, likely intentional config-like token).
  - Contains a special token in one long RandR message (`#%#...A`) that appears to be a runtime key-sequence placeholder and must remain intact.
- **Dependencies**:
  - Apple/Xcode `.strings` loading via bundle localization (`Japanese.lproj`).
  - UI code must request exact key strings; mismatches break lookup.
  - File encoding correctness is critical (content appears UTF-16 with BOM; rendered snippet shows mojibake when decoded incorrectly).
- **Integration role**:
  - Runtime text source for dialogs/menus in XQuartz when locale is Japanese (`ja`), tied to this lproj bundle.
- **Risks**:
  - Encoding/normalization corruption can silently break parsing or produce garbled UI text.
  - Placeholder/token mutation in long dialog strings can break runtime formatting/help text.
  - Source-English keys are fragile: upstream wording changes can orphan translations.
- **Study notes**:
  - Validate true on-disk encoding and parser acceptance (`plutil -lint` / localization build checks).
  - Diff against `English.lproj/Localizable.strings` to detect missing/obsolete keys.
  - Verify placeholder/token preservation across all locales.

### FILE: `sources/graphics/xserver/hw/xquartz/bundle/Resources/Japanese.lproj/locversion.plist`

- **Purpose**: Metadata declaring compatibility/versioning for the Japanese localization bundle.
- **Important symbols/config**:
  - `LprojCompatibleVersion = 106.3`
  - `LprojLocale = ja`
  - `LprojRevisionLevel = 1`
  - `LprojVersion = 106.3`
- **Dependencies**:
  - Consumed by XQuartz/Apple localization version management logic during packaging/runtime locale validation.
  - Must stay consistent with bundle/app localization version expectations.
- **Integration role**:
  - Acts as version gate/descriptor for `Japanese.lproj`, alongside the string resources.
- **Risks**:
  - Version drift from other lproj bundles or app-side expected version may cause locale rejection/fallback behavior.
  - Manual edits without synchronized release/version process can create hard-to-debug localization selection issues.
- **Study notes**:
  - Cross-check all `locversion.plist` files in sibling locales for consistent schema and aligned versioning.
  - Track when `LprojVersion` changes relative to string-table updates to ensure revision discipline.

