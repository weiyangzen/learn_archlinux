# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/ar.lproj/Localizable.strings

Source group: `group-022438-9dfe6d290645`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/hw/xquartz/bundle/Resources/ar.lproj/Localizable.strings`

- **Purpose:** Arabic localization table for XQuartz UI text (`.strings` key/value pairs), including quit confirmation, RandR mode prompts, startup `~/.xinitrc` warning, menu labels, and common buttons (`Allow`, `Cancel`, `Yes/No`, `Quit`, `Terminal`).
- **Important symbols/configuration:**  
  - Keys are English source strings/comments used as lookup IDs.  
  - Values are Arabic translations in UTF-16 style content (shown with NUL-separated bytes in the excerpt).  
  - Contains long operational prompts (quit impact, display-resolution switching behavior, startup environment guidance).
- **Dependencies:** macOS/XQuartz localization loading via `ar.lproj` + `Localizable.strings`; runtime string lookup APIs (e.g., Cocoa/Foundation localization path).
- **Integration role:** Supplies Arabic text for dialogs and menu actions in XQuartz’s macOS bundle resources, enabling locale-specific UX without code changes.
- **Risks:**  
  - Encoding sensitivity: file appears UTF-16; wrong encoding handling can corrupt strings.  
  - Placeholder/control-token fragility: sequence like `#%#...A` in RandR text suggests a format token/hotkey marker that must be preserved exactly.  
  - Terminology consistency and RTL readability issues can cause confusing safety prompts.
- **Study notes:**  
  - Verify exact runtime rendering for RTL layout, punctuation, and line breaks (`\n\n`).  
  - Compare token/accelerator markers against the base locale to ensure no placeholder drift.  
  - Prioritize QA on destructive-action dialogs (quit/unsaved changes, mode switching).

## `sources/graphics/xserver/hw/xquartz/bundle/Resources/ar.lproj/locversion.plist`

- **Purpose:** Localization metadata for the Arabic `lproj` bundle.
- **Important symbols/configuration:**  
  - `LprojLocale = ar`  
  - `LprojVersion = 106.3`  
  - `LprojCompatibleVersion = 106.3`  
  - `LprojRevisionLevel = 1`
- **Dependencies:** Apple plist format and localization/version management logic in packaging/build/runtime tooling.
- **Integration role:** Declares locale identity and revision/version compatibility for this localization resource set.
- **Risks:**  
  - Version mismatch with base resources can allow stale/incomplete translations to ship.  
  - Manual edits to version fields without process discipline can break compatibility tracking.
- **Study notes:**  
  - Track updates to source English strings alongside `LprojVersion`/revision bumps.  
  - Treat this file as release metadata; validate against project localization update workflow.

