# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/hr.lproj/Localizable.strings

Source group: `group-022452-ab17d3fa14f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/graphics/xserver/hw/xquartz/bundle/Resources/hr.lproj/Localizable.strings](/home/sansha/Github/learn_archlinux/sources/graphics/xserver/hw/xquartz/bundle/Resources/hr.lproj/Localizable.strings)

- **Purpose**
  - Croatian (`hr`) localization table for XQuartz UI strings (quit prompts, RandR mode prompt, startup `.xinitrc` dialog, menu/button labels).
  - Maps English source text keys to Croatian translations used at runtime by Cocoa/XQuartz localization lookup.

- **Important symbols/configuration**
  - Key-value `.strings` entries like `"Do you really want to quit X11?" = "Sigurno želite zatvoriti X11?";`.
  - Dialog/button tokens: `Allow`, `Always Allow`, `Cancel`, `Quit`, `Yes`, `No`, `Terminal`.
  - UX-critical long-form warnings:
    - quitting X11 (data-loss warning),
    - entering RandR mode (display resolution change behavior and restore flow),
    - `.xinitrc` migration prompt.
  - One string includes a placeholder-like token (`#%#...A`) for a key sequence; this must stay structurally intact across locales.

- **Dependencies**
  - Apple/Xcode localization loading for `.lproj` bundles and `.strings` parsing.
  - XQuartz UI code must request these exact source keys (English keys act as lookup IDs).

- **Integration role**
  - Part of `hr.lproj` resource bundle for Croatian language support in XQuartz.
  - Directly affects user-facing safety dialogs and consent actions; mistranslation can change perceived behavior or risk.

- **Risks**
  - File appears UTF-16-encoded (null bytes visible); editing with wrong encoding can corrupt parsing.
  - Some characters/placeholders appear garbled in this view, so accidental normalization/re-encoding could break special sequences.
  - Key drift risk: changing English key text breaks lookup unless code and all locales are updated.

- **Study notes**
  - Treat English LHS strings as stable identifiers, not copy text.
  - Validate with a plist/strings parser after edits (`plutil`/`genstrings` workflows) and spot-check rendered dialogs in `hr` locale.
  - Compare against base locale to detect missing/new keys.

---

### [sources/graphics/xserver/hw/xquartz/bundle/Resources/hr.lproj/locversion.plist](/home/sansha/Github/learn_archlinux/sources/graphics/xserver/hw/xquartz/bundle/Resources/hr.lproj/locversion.plist)

- **Purpose**
  - Localization metadata manifest for Croatian resource pack versioning/compatibility.

- **Important symbols/configuration**
  - `LprojLocale = hr`
  - `LprojVersion = 106.5`
  - `LprojCompatibleVersion = 106.5`
  - `LprojRevisionLevel = 1`

- **Dependencies**
  - Consumed by XQuartz/packaging or localization tooling to verify locale bundle compatibility with app/resource version.

- **Integration role**
  - Declares that this `hr.lproj` content matches compatibility/version `106.5`; helps prevent mismatched locale resources.

- **Risks**
  - Version mismatch can cause locale fallback or ignored resources depending on loader/tooling behavior.
  - Manual edits without synchronized upstream version bumps can create silent packaging/runtime inconsistencies.

- **Study notes**
  - Keep this file synchronized with upstream/base localization version changes.
  - When updating translations only, confirm whether `RevisionLevel` vs `Version` should change per project convention.

