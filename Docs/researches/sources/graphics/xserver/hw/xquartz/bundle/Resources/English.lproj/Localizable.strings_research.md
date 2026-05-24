# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/English.lproj/Localizable.strings

Source group: `group-022426-56da86c87a65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/xserver/hw/xquartz/bundle/Resources/English.lproj/Localizable.strings`

- **Purpose:** English localization table for XQuartz UI strings (dialogs, menu items, button labels, fatal error text).
- **Important symbols/configuration:**  
  - Keys are full English source strings mapped to identical English values (base-locale pattern).  
  - Covers quit confirmation, RandR mode consent, `.xinitrc` startup warning, update menu title, and fatal startup error messaging.  
  - Contains format token `%s` in fatal-error body; runtime inserts server error text.  
  - Includes nontrivial token in RandR text (`%#...#A`-like sequence) that appears to be a shortcut/modifier placeholder and should be treated as opaque.
- **Dependencies:** Consumed by macOS localization APIs (`NSLocalizedString`/bundle string lookup) from `English.lproj`; referenced by XQuartz Objective-C/C UI code paths for alerts/menus.
- **Integration role:** User-facing text layer for the XQuartz app bundle; ensures dialog/menu copy is centralized and localizable.
- **Risks:**  
  - File appears UTF-16 (NUL-delimited text); accidental UTF-8 rewrites can corrupt parsing.  
  - Placeholder/token integrity is critical (`%s`, shortcut token); translator edits can break runtime formatting.  
  - Some values look historically escaped/odd (e.g., `"Report..." = "Report& "`), so normalization without code audit may change UI behavior.
- **Study notes:**  
  - Verify actual encoding/BOM before edits (`iconv`/`plutil` checks).  
  - Cross-check where each key is referenced to confirm whether key text itself is API lookup key versus source-locale text literal.  
  - Treat unusual modifier/accelerator sequences as compatibility-sensitive legacy artifacts.

## FILE: `sources/graphics/xserver/hw/xquartz/bundle/Resources/English.lproj/locversion.plist`

- **Purpose:** Localization metadata manifest for this `English.lproj` bundle.
- **Important symbols/configuration:**  
  - `LprojLocale = en`  
  - `LprojCompatibleVersion = 105`  
  - `LprojVersion = 105`  
  - `LprojRevisionLevel = 1`
- **Dependencies:** Apple plist parsing and bundle/resource tooling; potentially used by XQuartz packaging/update logic to validate localization compatibility.
- **Integration role:** Version contract for the locale resource set, separate from actual strings content.
- **Risks:**  
  - Version drift between `locversion.plist` and actual resource changes can confuse compatibility/update checks.  
  - Manual edits without corresponding build/release conventions may break downstream localization management.
- **Study notes:**  
  - Track how `Lproj*` keys are consumed in build scripts/runtime before changing values.  
  - Keep version bumps synchronized with localization content and release process.

