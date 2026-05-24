# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/pt.lproj/Localizable.strings

Source group: `group-022462-c65e46849359`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/hw/xquartz/bundle/Resources/pt.lproj/Localizable.strings`

- **Purpose**: Portuguese (`pt`) localization table for XQuartz UI strings (quit confirmation, RandR mode prompts, startup `.xinitrc` warning, menu/button labels).
- **Important symbols/configuration**:
  - Key-value pairs use Apple `.strings` format: `"English source key" = "Portuguese translation";`.
  - Includes operational UI keys like:
    - `"Do you really want to quit X11?"`
    - `"Enter RandR mode?"`
    - `"Check for X11 Updates..."`
    - button/action keys: `"Allow"`, `"Always Allow"`, `"Cancel"`, `"Quit"`, `"Yes"`, `"No"`.
  - Contains a modifier mapping key: `"window item modifiers" = "command";`.
- **Dependencies**:
  - Loaded by macOS/XQuartz localization machinery via `pt.lproj`.
  - Runtime code must request exact source keys; mismatches break lookup.
- **Integration role**:
  - Provides Portuguese text for dialogs/menus while core logic stays language-neutral.
  - Supports XQuartz UX flows around app termination, display mode changes (RandR), and startup environment behavior.
- **Risks / quality concerns**:
  - File appears UTF-16 (visible NUL-separated bytes in excerpt); tooling must preserve encoding.
  - Some text shows mojibake/artifacts (`�`, control-like `#%#A`) suggesting encoding or placeholder corruption risk.
  - Long warning strings are high-impact for user trust; translation accuracy and placeholder integrity are critical.
- **Study notes**:
  - Verify canonical encoding with `file`/`iconv` before edits.
  - Cross-check suspicious placeholder sequence against base (likely `en.lproj`) to confirm intended shortcut token.
  - Run localization lint or runtime smoke test to catch broken keys/escaping.

## `sources/graphics/xserver/hw/xquartz/bundle/Resources/pt.lproj/locversion.plist`

- **Purpose**: Metadata manifest for the Portuguese localization bundle versioning/compatibility.
- **Important symbols/configuration**:
  - `LprojCompatibleVersion`: `106.3`
  - `LprojLocale`: `pt`
  - `LprojRevisionLevel`: `1`
  - `LprojVersion`: `106.3`
- **Dependencies**:
  - Consumed by XQuartz/macOS bundle localization/version checks.
  - Must stay consistent with app/resource version expectations.
- **Integration role**:
  - Declares that this `pt.lproj` resource set matches localization version `106.3`, enabling loader-side compatibility decisions.
- **Risks**:
  - Version drift between this plist and actual localized content can cause stale/incorrect locale packaging behavior.
  - Manual edits without synchronized release process may silently desync locale metadata.
- **Study notes**:
  - Compare values with sibling `*.lproj/locversion.plist` files for consistency.
  - Treat this as release metadata: update only with coordinated localization version bumps.

