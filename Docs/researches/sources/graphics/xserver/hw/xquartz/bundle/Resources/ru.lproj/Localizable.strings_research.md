# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/ru.lproj/Localizable.strings

Source group: `group-022468-7f82958def11`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/xserver/hw/xquartz/bundle/Resources/ru.lproj/Localizable.strings`

**Purpose**
- Russian (`ru`) localization table for XQuartz UI strings in the macOS bundle.
- Maps English source keys to Russian translations used in dialogs, buttons, menu items, and startup prompts.

**Important symbols / configuration**
- Core format: `"English key" = "Russian value";` in Apple `.strings` syntax.
- Contains user-facing flows:
  - Quit confirmation (`"Do you really want to quit X11?"`, unsaved-changes warning).
  - RandR mode permission/notification prompts (`"Enter RandR mode?"`, long display-reset explanation).
  - Common controls (`Allow`, `Always Allow`, `Cancel`, `Quit`, `Yes`, `No`, `Terminal`, `Mac Help`).
  - Startup `.xinitrc` migration warning text.
  - Menu item key: `"Check for X11 Updates..."`.
  - Key modifier label key: `"window item modifiers" = "command"` (appears intentionally untranslated).

**Dependencies**
- Consumed by Apple/Cocoa localization loading for `ru.lproj`.
- Keys must match exactly what XQuartz code/Interface files request via localization APIs (e.g., `NSLocalizedString`-style lookups).
- Tied to XQuartz UI behaviors (quit flow, RandR flow, update menu, startup config guidance).

**Integration role**
- Provides complete Russian UX text for safety-sensitive prompts and normal controls.
- Works alongside other locale bundles and locale metadata (`locversion.plist`) to determine compatibility/versioning.

**Risks**
- File appears UTF-16 with visible NUL/garbled rendering in this excerpt; wrong encoding handling can break parsing or produce mojibake.
- Placeholder/escape-sensitive content (`\n`, unusual token like `#%#...`) must stay byte-accurate; accidental edits can corrupt runtime text or shortcut hints.
- Inconsistent translation style or untranslated technical terms can confuse users in critical dialogs.

**Study notes**
- Verify actual on-disk encoding (`UTF-16` vs UTF-8) before editing.
- Compare key set against base locale to detect missing/stale keys.
- Pay extra review attention to long RandR and `.xinitrc` messages because they affect user decisions and recovery behavior.

---

## FILE: `sources/graphics/xserver/hw/xquartz/bundle/Resources/ru.lproj/locversion.plist`

**Purpose**
- Locale metadata manifest for Russian localization bundle versioning/compatibility.

**Important symbols / configuration**
- `LprojCompatibleVersion = 106.3`
- `LprojVersion = 106.3`
- `LprojLocale = ru`
- `LprojRevisionLevel = 1`

**Dependencies**
- Read by XQuartz/macOS bundle localization/version checks during packaging or runtime compatibility validation.
- Must stay aligned with bundle/base localization version scheme.

**Integration role**
- Declares that this Russian resource set targets localization version line `106.3`.
- Acts as coordination metadata for release/update processes of localized resources.

**Risks**
- Version mismatch with actual bundle/base resources can cause stale locale acceptance or rejection in tooling/runtime logic.
- Manual edits without synchronized release process may desynchronize translation assets and metadata.

**Study notes**
- Track when `Localizable.strings` changes require `LprojRevisionLevel` or version bumps.
- Confirm whether project policy treats `CompatibleVersion` and `Version` independently or in lockstep (here both are equal).

