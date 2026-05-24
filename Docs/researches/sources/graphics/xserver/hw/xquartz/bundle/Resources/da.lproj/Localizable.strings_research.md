# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/da.lproj/Localizable.strings

Source group: `group-022444-e5acfe4930b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/xserver/hw/xquartz/bundle/Resources/da.lproj/Localizable.strings`
- **Purpose:** Danish (`da`) localization table for XQuartz UI text, mainly confirmation dialogs, menu labels, and button captions.
- **Important symbols/configuration:** Standard Apple `.strings` key/value entries where the **English source text is the key** and Danish translation is the value (e.g., quit warnings, RandR mode prompts, startup `~/.xinitrc` warning, update menu text, common buttons like `Allow`, `Cancel`, `Yes`, `No`).
- **Dependencies:** Loaded by macOS Foundation/AppKit localization mechanisms using bundle locale folder `da.lproj`; depends on code using exact string keys at runtime (`NSLocalizedString`-style lookup behavior).
- **Integration role:** Provides end-user Danish text for XQuartz bundle resources; affects safety-critical UX copy (quit/loss-of-unsaved-work dialogs, display mode switch warnings).
- **Risks:**
  - File appears UTF-16 (null-separated bytes); mishandling encoding can break parsing or produce mojibake.
  - Some characters/placeholders in the excerpt look corrupted (e.g., `�`, and unusual token like `#%#...A`), suggesting potential control-sequence/format-token fragility.
  - Since keys are full English sentences, upstream copy changes can silently break localization lookup.
  - Long warning strings increase risk of truncation or placeholder mismatch in UI.
- **Study notes:** Verify actual on-disk encoding/BOM and escaped control sequences; compare with `en.lproj/Localizable.strings` for key parity and token fidelity; run a locale smoke test for quit/RandR/xinitrc dialogs.

### `sources/graphics/xserver/hw/xquartz/bundle/Resources/da.lproj/locversion.plist`
- **Purpose:** Metadata manifest for this `da.lproj` localization bundle.
- **Important symbols/configuration:**  
  - `LprojLocale = da`  
  - `LprojVersion = 106.3`  
  - `LprojCompatibleVersion = 106.3`  
  - `LprojRevisionLevel = 1`
- **Dependencies:** Consumed by XQuartz/macOS bundle localization/versioning logic for lproj compatibility tracking.
- **Integration role:** Declares locale identity and version compatibility so this translation set can be matched to the corresponding app/resource version.
- **Risks:** Version drift (plist version not matching actual string updates) can cause stale or inconsistent localization package state.
- **Study notes:** Cross-check these version fields against sibling `*.lproj/locversion.plist` files and current XQuartz release metadata to ensure synchronized localization revisions.

