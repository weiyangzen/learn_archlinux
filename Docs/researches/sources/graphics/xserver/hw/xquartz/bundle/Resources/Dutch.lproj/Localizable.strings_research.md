# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/Dutch.lproj/Localizable.strings

Source group: `group-022424-3fd7e8bdba7f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/xserver/hw/xquartz/bundle/Resources/Dutch.lproj/Localizable.strings`

**Purpose**
Dutch (`nl`) localization table for XQuartz UI text (dialogs, menu items, buttons) via key-value string mappings.

**Important symbols/configuration**
- Maps English source strings to Dutch translations, including:
  - Quit confirmation title/body (`"Do you really want to quit X11?"`, unsaved-work warning).
  - RandR mode prompt and explanatory warning text.
  - Common actions (`"Allow"`, `"Always Allow"`, `"Cancel"`, `"Quit"`, `"Yes"`, `"No"`).
  - Startup `.xinitrc` migration dialog text.
  - Menu/config label keys like `"window item modifiers"` and update menu title.
- File content appears UTF-16-style (NUL-separated characters), typical for some `.strings` outputs.

**Dependencies**
- Consumed by Cocoa/XQuartz localization lookup (`NSLocalizedString`-style key resolution).
- Coupled to exact English key text in source code; key drift breaks lookup.

**Integration role**
- Supplies Dutch strings at runtime when `Dutch.lproj`/`nl` locale is active.
- Supports user-facing flows around quitting, display mode switching, startup config, and menu labeling.

**Risks**
- One long RandR string includes suspicious control-like fragment (`#%#A`), which may be a formatting token, encoding artifact, or corrupted placeholder.
- Potential translation quality/consistency issues (mixed untranslated tokens like `"Mac Help"`, `"Terminal"`).
- Exact-string keys are brittle: any upstream English key edits invalidate translations silently.

**Study notes**
- Verify whether special token sequences are expected accelerator placeholders in XQuartz or encoding corruption.
- Compare against base/English `.strings` to ensure key parity and no missing entries.
- Confirm encoding expectations in build tooling (UTF-16 vs UTF-8 `.strings` handling).

---

## FILE: `sources/graphics/xserver/hw/xquartz/bundle/Resources/Dutch.lproj/locversion.plist`

**Purpose**
Localization metadata for the Dutch `.lproj` bundle: locale code, compatibility/version, revision.

**Important symbols/configuration**
- `LprojLocale = nl`
- `LprojCompatibleVersion = 106.3`
- `LprojVersion = 106.3`
- `LprojRevisionLevel = 1`

**Dependencies**
- Used by XQuartz/packaging/localization version checks that coordinate resource compatibility with app versioning.

**Integration role**
- Declares that Dutch resources match localization version `106.3`; likely used to validate/update localized assets.

**Risks**
- Version mismatch against app/base locale could cause stale or skipped localization updates.
- Revision level is minimal (`1`), so change tracking depends on external process discipline.

**Study notes**
- Cross-check these values against other locale `locversion.plist` files and the main XQuartz bundle version.
- If strings are updated, ensure revision/version bump policy is followed consistently.

