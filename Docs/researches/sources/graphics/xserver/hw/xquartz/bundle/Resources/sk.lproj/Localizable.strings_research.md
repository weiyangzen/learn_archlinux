# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/sk.lproj/Localizable.strings

Source group: `group-022470-c1f1974940d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/hw/xquartz/bundle/Resources/sk.lproj/Localizable.strings`

**Purpose**
- Slovak (`sk`) localization table for XQuartz UI strings (dialogs, menu items, buttons, startup prompts).

**Important symbols / configuration**
- Standard Apple `.strings` key-value mappings where keys are English source strings and values are Slovak translations.
- Covers critical UX flows:
  - Quit confirmation (`"Do you really want to quit X11?"`, unsaved work warning).
  - RandR mode transition/permission messaging (`"Enter RandR mode?"` and long explanatory prompt).
  - Generic actions (`Allow`, `Always Allow`, `Cancel`, `Quit`, `Yes`, `No`).
  - Startup `.xinitrc` migration dialog text.
  - Menu strings (e.g., update check entry, Terminal label).
- Includes placeholder-like token sequence in RandR text (`#%#...A`), likely substituted at runtime for a key chord.

**Dependencies**
- Consumed by Cocoa/Foundation localization APIs (`NSBundle`/`NSLocalizedString`) in XQuartz app code.
- Tied to exact source-English keys; key text changes in code will break lookup unless this file is updated.

**Integration role**
- Provides locale-specific UI text for `sk.lproj`, loaded when Slovak is active.
- Impacts safety/consent dialogs; translation quality directly affects user decisions.

**Risks**
- File appears UTF-16 with visible mojibake in this view; tooling that assumes UTF-8 may corrupt diacritics.
- Long string keys are fragile; punctuation/whitespace drift can cause untranslated fallback to English.
- Placeholder token mishandling could produce broken instructional text.
- Some translator comments are generic (“No comment provided…”), making semantic intent less explicit for maintenance.

**Study notes**
- Verify actual on-disk encoding before edits (`UTF-16` vs `UTF-8` conversion path).
- Cross-check tokenized strings for format specifiers/placeholders preservation.
- Compare with `en.lproj/Localizable.strings` to detect stale/missing keys.

---

## `sources/graphics/xserver/hw/xquartz/bundle/Resources/sk.lproj/locversion.plist`

**Purpose**
- Localization metadata manifest for Slovak lproj bundle compatibility/version tracking.

**Important symbols / configuration**
- `LprojLocale = sk` identifies locale.
- `LprojVersion = 106.5` and `LprojCompatibleVersion = 106.5` define version/compat baseline.
- `LprojRevisionLevel = 1` indicates revision increment within that version line.

**Dependencies**
- Read by XQuartz/Apple bundle localization versioning logic during packaging/runtime checks.
- Must remain consistent with project’s localization version expectations.

**Integration role**
- Acts as control metadata alongside localized resources in `sk.lproj`; helps determine whether this locale pack matches app expectations.

**Risks**
- Version mismatch vs other locale bundles or app bundle metadata can cause locale exclusion or stale-resource acceptance.
- Manual edits without synchronized release/version process can desync localization QA state.

**Study notes**
- Compare all `*.lproj/locversion.plist` files for parity.
- Trace where `LprojCompatibleVersion` is enforced in build/runtime scripts to understand upgrade behavior.

