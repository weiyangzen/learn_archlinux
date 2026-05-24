# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/he.lproj/Localizable.strings

Source group: `group-022450-d4e6a5001eaf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## File: `sources/graphics/xserver/hw/xquartz/bundle/Resources/he.lproj/Localizable.strings`

- **Purpose**
  - Hebrew (`he`) localization table for XQuartz UI text in macOS bundle resources.
  - Maps English source strings (keys) to Hebrew translations (values) for dialogs, buttons, and menu items.

- **Important symbols / configuration**
  - Key strings include quit-confirmation flows (`"Do you really want to quit X11?"`, unsaved-work warning).
  - RandR permission/state-change prompts (`"Enter RandR mode?"`, resolution-change explanatory dialog).
  - Common UI actions (`"Allow"`, `"Always Allow"`, `"Cancel"`, `"Quit"`, `"Yes"`, `"No"`, `"Terminal"`).
  - Startup `.xinitrc` migration prompt (long multi-line message).
  - Update menu entry (`"Check for X11 Updates..."`).
  - File appears UTF-16 encoded (NUL-separated glyphs in excerpt), which is common for older `.strings` files.

- **Dependencies**
  - Consumed by Apple localization/resource loading (`*.lproj` + `Localizable.strings` conventions).
  - Depends on exact key matching with source code `NSLocalizedString`/equivalent lookups in XQuartz.
  - Tied to XQuartz UI behavior paths: quit flow, RandR mode prompts, startup environment prompts, menu labels.

- **Integration role**
  - Runtime text layer for Hebrew users; no logic, but directly affects UX clarity and safety prompts.
  - Serves as locale-specific counterpart to base/English localization files.

- **Risks**
  - Encoding/editing risk: incorrect editor settings can corrupt UTF-16 `.strings`.
  - Key drift risk: if English keys change in code but this file is not updated, fallback/missing localization occurs.
  - Placeholder/escape risk in long dialog text (newlines, special key sequence token like `#%#\030A`) can break formatting if altered.
  - Potential translation quality/consistency issues are not verifiable from this excerpt alone.

- **Study notes**
  - Compare against the canonical English `.strings` to verify full key coverage and token parity.
  - Validate with `plutil -lint` and runtime smoke test under Hebrew locale.
  - Check whether project is migrating to `.stringsdict`/UTF-8 workflows; if not, preserve current encoding discipline.

## File: `sources/graphics/xserver/hw/xquartz/bundle/Resources/he.lproj/locversion.plist`

- **Purpose**
  - Locale metadata/version manifest for Hebrew resource bundle.

- **Important symbols / configuration**
  - `LprojLocale = he`
  - `LprojVersion = 106.5`
  - `LprojCompatibleVersion = 106.5`
  - `LprojRevisionLevel = 1`

- **Dependencies**
  - Used by XQuartz/macOS bundle localization versioning mechanisms.
  - Should remain consistent with project-wide localization version expectations.

- **Integration role**
  - Declares compatibility/version for this locale pack, likely used during packaging/update validation.

- **Risks**
  - Version skew between `locversion.plist` and actual localized content can cause maintenance confusion.
  - If tooling expects synchronized versions across locales, stale values may block or misreport localization state.

- **Study notes**
  - Cross-check same plist fields in other `*.lproj/locversion.plist` files for consistency.
  - Confirm whether `106.5` corresponds to a specific XQuartz release tag/build baseline.

