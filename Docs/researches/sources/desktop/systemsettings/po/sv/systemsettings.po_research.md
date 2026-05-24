# Research: sources/desktop/systemsettings/po/sv/systemsettings.po

Source group: `group-017638-bda753489cda`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/systemsettings/po/sv/systemsettings.po`

### Purpose
Swedish (`sv`) GNU gettext PO catalog for KDE System Settings / Info Center UI strings. It localizes runtime text emitted from C++ (`app/*.cpp`, `runner/*.cpp`) and QML/UI (`app/qml/*.qml`, `app/externalModule.ui`).

### Important Symbols / Configuration
- PO header metadata:
  - `Project-Id-Version: systemsettings`
  - `POT-Creation-Date: 2026-04-25`
  - `PO-Revision-Date: 2025-08-09`
  - `Language: sv`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
- Translator identity/context:
  - `msgctxt "NAME OF TRANSLATORS"` / `"EMAIL OF TRANSLATORS"`
- Context-sensitive translation keys:
  - `msgctxt` used for disambiguation (e.g. back button action, search-no-results message, option descriptions).
- Formatting marker:
  - `#, kde-format` indicates KDE i18n formatting expectations (`%1` placeholders, etc.).
- Lifecycle markers:
  - `#, fuzzy` present on at least one entry (`Back`) indicates potentially unreviewed translation.
  - `#~` obsolete/deprecated entries preserved for history, not active at runtime.

### Dependencies
- KDE i18n stack (KI18n/gettext tooling) consumes this file.
- Source string extraction from referenced files:
  - `app/main.cpp`, `app/ModuleView.cpp`, `app/SettingsBase.cpp`, `app/SidebarMode.cpp`
  - `app/qml/*.qml`
  - `runner/systemsettingsrunner.cpp`
- Build/release localization workflow depends on POT sync and translator updates.

### Integration Role
- Acts as locale resource bound to original `msgid` keys.
- Supplies Swedish text for:
  - App identity/description (`System Settings`, `Info Center`)
  - Navigation and actions (`Back`, `Show menu`, apply/reset prompts)
  - Search/runner descriptions
  - Error/confirmation UX (unsaved changes dialog)
- Directly impacts usability/accessibility for Swedish-speaking users.

### Risks
- Staleness risk: `POT-Creation-Date` is newer than `PO-Revision-Date`; new/changed upstream strings may be untranslated.
- `fuzzy` entries may ship with less reliable wording if not reviewed.
- Placeholder integrity risk (`%1`): mistranslation or placeholder order changes can break runtime text quality.
- Obsolete `#~` volume can obscure active catalog during manual review if not filtered.

### Study Notes
- This file is data-only (no logic), but it is operationally critical for UX quality.
- For audits, focus on:
  - Untranslated/fuzzy entries
  - Placeholder consistency
  - Context correctness where identical English strings have multiple meanings.
- If researching behavior changes in System Settings UI, map new/modified `msgid`s in source to missing Swedish entries here.

