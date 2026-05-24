# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/zh_TW.lproj/Localizable.strings

Source group: `group-022482-7dd1d6057c3c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/xserver/hw/xquartz/bundle/Resources/zh_TW.lproj/Localizable.strings`

- Purpose: Traditional Chinese (`zh_TW`) localization table for XQuartz UI text (quit prompts, RandR mode prompt, startup `.xinitrc` warning, menu items, common buttons).
- Important symbols/configuration: Key-value string pairs where the key is the canonical English UI text and the value is localized text. Notable keys include:
  - `Do you really want to quit X11?`
  - `Any open X11 applications will stop immediately...`
  - `Enter RandR mode?`
  - `Allow`, `Always Allow`, `Cancel`, `Quit`, `Yes`, `No`, `Terminal`
  - `window item modifiers` mapped to `command`
  - `Check for X11 Updates...`
- Dependencies: Consumed by Cocoa/Foundation localization loading (`*.lproj/Localizable.strings`) and whatever XQuartz Objective-C/C code calls localized string lookup (likely `NSLocalizedString` or equivalent).
- Integration role: Supplies runtime UI copy for `zh_TW` locale in the XQuartz app bundle; directly affects dialog safety messaging and menu usability.
- Risks:
  - File appears UTF-16 encoded; if edited/saved with wrong encoding, localization lookup may fail or text may corrupt.
  - Several comments are generic (“No comment provided by engineer”), so translator intent/context can be unclear.
  - Long warning/prompt strings are high-risk for truncation or wording drift versus source English.
  - Key strings are source-text keys; any upstream English key change can silently break localization mapping.
- Study notes:
  - The visible garbled characters in this excerpt are consistent with UTF-16 content shown in a non-ideal view, not necessarily broken translations.
  - This file is content/config only (no logic), but it is UX-critical because it includes destructive-action warnings.

### `sources/graphics/xserver/hw/xquartz/bundle/Resources/zh_TW.lproj/locversion.plist`

- Purpose: Metadata manifest describing this locale pack’s compatibility/versioning.
- Important symbols/configuration:
  - `LprojLocale = zh_TW`
  - `LprojVersion = 106.3`
  - `LprojCompatibleVersion = 106.3`
  - `LprojRevisionLevel = 1`
- Dependencies: Read by XQuartz/Apple localization bundle tooling to determine whether this `.lproj` resources set matches expected app/resource version.
- Integration role: Version gate/descriptor for the `zh_TW` localization resources; helps packaging/runtime decide compatibility.
- Risks:
  - Version mismatch with base resources can cause stale or rejected localization assets.
  - Manual edits without coordinated bundle version updates can create hard-to-diagnose localization inconsistencies.
- Study notes:
  - Structure is standard Apple plist 1.0 XML; no executable behavior, but release-engineering sensitive.

