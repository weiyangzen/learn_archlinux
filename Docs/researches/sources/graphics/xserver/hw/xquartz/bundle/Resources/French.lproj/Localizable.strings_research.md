# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/French.lproj/Localizable.strings

Source group: `group-022428-4e9ff8d38ef5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/hw/xquartz/bundle/Resources/French.lproj/Localizable.strings`

- **Purpose**: French localization table for XQuartz UI text (quit confirmations, RandR resolution-change prompts, menu/actions, startup `.xinitrc` warning, common buttons).
- **Important symbols/configuration**:
  - Key-value pairs are English source strings -> French translations.
  - Includes critical UX keys like `"Do you really want to quit X11?"`, `"Enter RandR mode?"`, `"Allow"`, `"Always Allow"`, `"Quit"`, `"Check for X11 Updates..."`.
  - Contains format/control-like fragments such as `#%#A` (likely shortcut placeholder) and `&` (menu mnemonic marker).
- **Dependencies**:
  - Depends on macOS bundle localization lookup (`French.lproj`) and exact key matching with strings used in code.
  - Functionally coupled to XQuartz UI flows (quit path, display mode switching, update menu, startup behavior).
- **Integration role**: Provides runtime French text when locale resolves to `fr`, without code changes; this is part of the resource-layer i18n contract.
- **Risks**:
  - File appears UTF-16 with visible mojibake/control artifacts in this view; encoding mishandling can break parsing or display garbled accents.
  - Placeholder/mnemonic tokens (`#%#A`, `&`) are fragile; mistranslation or accidental edits can break shortcut/help text semantics.
  - Long warning strings are high-risk for truncation or punctuation/escaping issues (`\n\n`, apostrophes, accented characters).
- **Study notes**:
  - Validate with `plutil`/string parser and confirm canonical encoding (commonly UTF-16 for legacy `.strings`).
  - Diff against base `Localizable.strings` to catch missing/extra keys.
  - Smoke-test UI dialogs in French locale for rendering, shortcuts, and line breaks.

## `sources/graphics/xserver/hw/xquartz/bundle/Resources/French.lproj/locversion.plist`

- **Purpose**: Localization metadata manifest for the French `.lproj` resource set.
- **Important symbols/configuration**:
  - `LprojLocale = fr`
  - `LprojCompatibleVersion = 106`
  - `LprojVersion = 106`
  - `LprojRevisionLevel = 1`
- **Dependencies**:
  - Consumed by XQuartz/macOS localization packaging/version checks.
  - Must remain consistent with bundle/resource version expectations.
- **Integration role**: Declares compatibility/version identity of this locale pack so the bundle loader/update tooling can treat it as valid and current.
- **Risks**:
  - Version mismatch with other locale packs or app expectations can cause stale localization acceptance/rejection behavior.
  - Manual edits without coordinated version policy can create hard-to-debug deployment inconsistencies.
- **Study notes**:
  - Track these values alongside upstream XQuartz release/resource version bumps.
  - Audit all `*.lproj/locversion.plist` files for consistency across locales.

