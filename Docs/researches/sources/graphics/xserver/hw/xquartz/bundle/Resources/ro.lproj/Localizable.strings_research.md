# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/ro.lproj/Localizable.strings

Source group: `group-022466-1bd5cb423ca9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/hw/xquartz/bundle/Resources/ro.lproj/Localizable.strings`

- **Purpose**: Romanian (`ro`) localization table for XQuartz UI text, mainly confirmation dialogs, menu labels, and permission-style prompts.
- **Important symbols/configuration**:
  - Standard Apple `.strings` key-value pairs (`"English source" = "Romanian translation";`).
  - High-impact dialog keys include:
    - Quit confirmation (`"Do you really want to quit X11?"` and data-loss warning).
    - RandR mode switch prompt (`"Enter RandR mode?"`) and long explanatory text.
    - Startup `.xinitrc` migration warning dialog.
  - Common action labels: `"Allow"`, `"Always Allow"`, `"Cancel"`, `"Quit"`, `"Yes"`, `"No"`, `"Terminal"`, `"Mac Help"`.
  - Menu text: `"Check for X11 Updates..."`.
- **Dependencies**:
  - Loaded by Apple Foundation/Cocoa localization lookup (`NSBundle`/`NSLocalizedString`) in XQuartz app/bundle code.
  - Coupled to exact source-language keys; key text drift in code breaks lookup.
- **Integration role**:
  - Supplies Romanian UI copy for runtime dialogs and menu items without code changes.
  - Supports user-facing flows where wrong wording can cause destructive actions (quit, display mode changes).
- **Risks**:
  - File appears UTF-16 with BOM; mojibake in the snippet indicates decoding/encoding sensitivity. Re-saving with wrong encoding can corrupt diacritics or parser behavior.
  - Some placeholders/special tokens (for example key-sequence marker like `#%#...A`) must remain structurally intact across translations.
  - Long safety dialogs are easy to mistranslate/truncate, affecting user comprehension.
- **Study notes**:
  - Validate with `plutil`/runtime load plus an XQuartz UI smoke test in Romanian locale.
  - Compare keys against `en.lproj/Localizable.strings` to catch missing/obsolete entries.
  - Treat source key strings as stable IDs in this legacy format.

## `sources/graphics/xserver/hw/xquartz/bundle/Resources/ro.lproj/locversion.plist`

- **Purpose**: Localization metadata manifest for the Romanian lproj bundle.
- **Important symbols/configuration**:
  - `LprojCompatibleVersion`: `106.5`
  - `LprojLocale`: `ro`
  - `LprojRevisionLevel`: `1`
  - `LprojVersion`: `106.5`
- **Dependencies**:
  - Consumed by XQuartz/packaging localization version checks (build/install/runtime metadata path).
  - Must align with bundle/versioning conventions used by other `*.lproj` directories.
- **Integration role**:
  - Declares compatibility and revision of Romanian resources so the app can validate/select locale assets.
- **Risks**:
  - Version mismatch with app or other locale manifests can cause localization to be ignored or treated as stale.
  - Manual edits can introduce plist-format errors; XML structure must remain valid.
- **Study notes**:
  - Cross-check version fields against sibling locale `locversion.plist` files and release version policy.
  - Keep locale tag (`ro`) consistent with folder name `ro.lproj`.

