# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/tr.lproj/Localizable.strings

Source group: `group-022476-c7846f669786`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/xserver/hw/xquartz/bundle/Resources/tr.lproj/Localizable.strings`

**Purpose**
- Turkish (`tr`) localization table for XQuartz UI strings (dialogs, menu actions, buttons, prompts).

**Important symbols / configuration**
- Standard Apple `.strings` key-value mappings, with English source keys and Turkish translations.
- Covers critical UX flows:
  - Quit confirmation (`"Do you really want to quit X11?"`, unsaved work warning).
  - RandR mode switch confirmation and explanatory text.
  - Startup `.xinitrc` migration prompt.
  - Common actions (`Allow`, `Always Allow`, `Cancel`, `Quit`, `Yes`, `No`, `Terminal`).
  - Menu text (`"Check for X11 Updates..."`).
- Includes format/special token-like content in one long RandR message (`#%#...A`) that likely maps to a key-sequence placeholder.

**Dependencies**
- Consumed by Cocoa/Foundation localization lookup (`NSLocalizedString`-style usage in XQuartz bundle).
- Depends on correct `.lproj` placement (`tr.lproj`) and exact key matching with base language strings.

**Integration role**
- User-facing translation layer for Turkish locale in XQuartz app bundle.
- Directly affects safety/consent dialogs (quit/data loss, display mode changes), so wording accuracy is operationally important.

**Risks**
- File content appears UTF-16-style in this extract (null-separated characters); tooling that assumes UTF-8 can corrupt text.
- Visible mojibake/garbled Turkish characters in this view suggests potential encoding/rendering mismatch during extraction/review.
- Any key drift from base English strings causes fallback to default language silently.
- Placeholder/token segments (`#%#...`) are fragile if translators alter them.

**Study notes**
- Verify on-disk encoding and normalize editor/toolchain behavior before edits.
- Diff against base `Localizable.strings` to ensure key completeness.
- Add validation pass for placeholder integrity and unescaped newline handling in long multi-line prompts.

---

### `sources/graphics/xserver/hw/xquartz/bundle/Resources/tr.lproj/locversion.plist`

**Purpose**
- Metadata plist describing Turkish localization pack version compatibility.

**Important symbols / configuration**
- `LprojLocale = tr`
- `LprojCompatibleVersion = 106.5`
- `LprojVersion = 106.5`
- `LprojRevisionLevel = 1`

**Dependencies**
- Read by bundle/versioning logic for localization resource management in XQuartz packaging/runtime.

**Integration role**
- Acts as localization manifest/version gate so the `tr.lproj` resources can be matched to expected app/localization version.

**Risks**
- Version mismatch (`LprojCompatibleVersion` vs app expectations) can disable or mis-prioritize locale resources.
- Manual edits without synchronized release/version updates can create subtle localization selection issues.

**Study notes**
- Keep this file synchronized with upstream bundle localization versioning policy.
- When updating Turkish strings for a release, confirm whether `LprojRevisionLevel` or `LprojVersion` must be bumped.

