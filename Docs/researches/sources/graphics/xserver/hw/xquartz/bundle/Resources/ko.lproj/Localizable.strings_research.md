# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/ko.lproj/Localizable.strings

Source group: `group-022456-6681037eae03`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/hw/xquartz/bundle/Resources/ko.lproj/Localizable.strings`

- **Purpose**
  - Korean (`ko`) localization map for XQuartz/X11 UI strings.
  - Maps English source keys to Korean translations used in dialogs, buttons, and menu items.

- **Important symbols / configuration**
  - High-impact dialog keys:
    - Quit confirmation (`"Do you really want to quit X11?"`)
    - Quit warning about unsaved work
    - RandR mode prompt (`"Enter RandR mode?"`) and long explanatory message
    - Startup `.xinitrc` migration/rename prompt
  - Common action labels: `"Allow"`, `"Always Allow"`, `"Cancel"`, `"Quit"`, `"Yes"`, `"No"`, `"Terminal"`, `"Mac Help"`.
  - Non-UI behavior-like key: `"window item modifiers" = "command"` (not translated, likely semantic mapping).
  - Menu label: `"Check for X11 Updates..."`.

- **Dependencies**
  - Depends on exact key matching from source code (likely `NSLocalizedString`/bundle lookup).
  - Depends on `.strings` parser rules: escaped newlines (`\n\n`), punctuation, and token preservation (e.g., `#%#A` in RandR text).
  - File appears UTF-16 in snippet (null-separated characters), so correct encoding handling is required.

- **Integration role**
  - Runtime locale resource under `ko.lproj`; if key lookup fails, UI typically falls back to base/English strings.
  - Supports user-facing safety/permission flows (quit, display mode changes, startup environment behavior).

- **Risks**
  - **Encoding/mojibake risk:** provided excerpt shows garbled glyphs; wrong editor/encoding can corrupt translations.
  - **Token integrity risk:** placeholder/control tokens and escapes must remain exact.
  - **Key drift risk:** any source-key text change breaks lookup silently and reverts to fallback language.

- **Study notes**
  - Verify with a UTF-16-aware viewer/editor before modifying.
  - Compare this file against base `Localizable.strings` to detect missing/stale keys.
  - Pay extra attention to long warning paragraphs and embedded control tokens during diff/review.

## `sources/graphics/xserver/hw/xquartz/bundle/Resources/ko.lproj/locversion.plist`

- **Purpose**
  - Localization metadata/version manifest for the Korean lproj bundle.

- **Important symbols / configuration**
  - `LprojLocale = "ko"`
  - `LprojVersion = "106.3"`
  - `LprojCompatibleVersion = "106.3"`
  - `LprojRevisionLevel = "1"`

- **Dependencies**
  - Consumed by XQuartz localization/version management logic (or related packaging scripts) to assess locale compatibility/revision.
  - XML plist format must remain valid (`plist 1.0`).

- **Integration role**
  - Acts as bundle-level version contract for `ko.lproj`, tied to the corresponding string resources.

- **Risks**
  - Version mismatch with upstream/base resources can indicate stale translations.
  - Manual edits may desync metadata from actual translated content.

- **Study notes**
  - Cross-check these values against sibling `*.lproj/locversion.plist` files and current XQuartz release metadata.
  - If strings are updated, confirm whether `LprojRevisionLevel` (or version fields) should also be bumped.

