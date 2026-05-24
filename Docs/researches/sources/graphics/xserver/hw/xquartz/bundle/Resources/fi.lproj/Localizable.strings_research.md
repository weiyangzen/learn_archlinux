# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/fi.lproj/Localizable.strings

Source group: `group-022448-4276e3acbd1d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/xserver/hw/xquartz/bundle/Resources/fi.lproj/Localizable.strings`

- **Purpose**
  - Finnish (`fi`) localization table for XQuartz/X11 UI strings: quit confirmation, RandR mode switch warnings, generic dialog buttons, Terminal label, startup `~/.xinitrc` migration prompt, and update menu text.

- **Important symbols / configuration**
  - Standard Apple `.strings` key-value pairs: English source string keys mapped to Finnish translations.
  - Includes operational UI text keys such as:
    - `"Do you really want to quit X11?"`
    - `"Enter RandR mode?"`
    - `"Allow"`, `"Always Allow"`, `"Cancel"`, `"Quit"`, `"Yes"`, `"No"`
    - `"window item modifiers"` → `"command"` (behavioral label/config-like string)
    - `"Check for X11 Updates..."`

- **Dependencies**
  - Consumed by macOS localization runtime (`NSBundle`/`NSLocalizedString` style lookup) for `fi.lproj`.
  - Must stay aligned with keys referenced in XQuartz UI code/NIBs/menu resources.

- **Integration role**
  - Provides Finnish user-facing text for safety-critical dialogs (quit/data loss, display mode changes) and startup UX.
  - Acts as a locale override layer without changing application logic.

- **Risks**
  - Snippet shows UTF-16-style null-separated text and visible mojibake artifacts (`�`), suggesting encoding/view mismatch or possible character corruption risk during tooling/edits.
  - Long instructional strings and special token fragment (`#%#...A`) are fragile; accidental edits can break formatting or key-substitution behavior.
  - If source English keys change upstream, translations silently stop applying.

- **Study notes**
  - Verify file encoding before edits (commonly UTF-16 for older Apple `.strings`).
  - Cross-check against base/English `Localizable.strings` for key completeness and stale/missing entries.
  - Validate rendered dialogs in Finnish locale to catch truncation and placeholder/token issues.

---

### `sources/graphics/xserver/hw/xquartz/bundle/Resources/fi.lproj/locversion.plist`

- **Purpose**
  - Locale metadata manifest for Finnish localization bundle.

- **Important symbols / configuration**
  - `LprojCompatibleVersion`: `106.3`
  - `LprojLocale`: `fi`
  - `LprojRevisionLevel`: `1`
  - `LprojVersion`: `106.3`

- **Dependencies**
  - Used by XQuartz/Apple bundle localization/versioning flow that tracks locale resource compatibility.

- **Integration role**
  - Declares that `fi.lproj` resources match version `106.3` and revision `1`, enabling tooling/runtime consistency checks.

- **Risks**
  - Version drift vs other locale bundles or app bundle version can cause packaging/compatibility mismatches.
  - Manual edits without synchronized updates to localized assets may produce misleading metadata.

- **Study notes**
  - Compare this plist with sibling locale `locversion.plist` files to confirm version parity.
  - Treat as release metadata: update only with intentional localization revision/version changes.

