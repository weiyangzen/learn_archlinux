# Research: sources/desktop/systemsettings/po/tr/systemsettings.po

Source group: `group-017644-94ec6d7e5a97`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/systemsettings/po/tr/systemsettings.po`

**Purpose**
- Turkish (`tr`) localization catalog for KDE System Settings / Info Center UI strings.
- Maps source `msgid` strings from C++/QML/UI files to Turkish `msgstr` translations used at runtime.

**Important symbols / configuration**
- PO header metadata defines project and l10n behavior:
  - `Project-Id-Version: systemsettings`
  - `POT-Creation-Date: 2026-04-25`
  - `PO-Revision-Date: 2026-05-02`
  - `Language: tr`
  - `Plural-Forms: nplurals=2; plural=(n > 1);`
  - `X-Generator: Lokalize 25.12.3`
- Context-sensitive entries use `msgctxt` to disambiguate identical English strings (for translators and runtime lookup).
- Format placeholders appear in strings like `%1` and runner token `:q:` and must remain intact in translations.
- Contains active entries and obsolete historical entries prefixed with `#~`.

**Dependencies**
- GNU gettext PO format and KDE i18n tooling (`kde-format` markers).
- Extracted from source modules referenced in comments, e.g.:
  - `app/main.cpp`, `app/ModuleView.cpp`, `app/SettingsBase.cpp`
  - `app/qml/*.qml`
  - `runner/systemsettingsrunner.cpp`
- Translation workflow depends on KDE l10n infra (`bugs.kde.org`, language team ownership).

**Integration role**
- Provides Turkish UI text for:
  - App identity and descriptions (“System Settings”, “Info Center”).
  - Navigation/actions (“Back”, “Show menu”, “Apply Settings”).
  - State/warnings (unsaved changes dialog).
  - CLI/help text (module listing/options).
  - KRunner integration text for system settings search.
- Ensures consistent localized UX across QWidget/QML/runner surfaces.

**Risks**
- Placeholder integrity risk: mistranslating/removing `%1` or `:q:` can break runtime formatting or search prompt semantics.
- Context risk: same English string in different contexts may need different Turkish wording; incorrect `msgctxt` pairing causes wrong rendering.
- Drift risk: source strings may change after POT update; untranslated/fuzzy gaps can surface in UI.
- Obsolete `#~` entries can confuse maintenance if mistaken for active strings.

**Study notes**
- Verify high-risk entries first: formatted strings, multi-line dialogs, and command-line option descriptions.
- Compare with source references when reviewing semantic accuracy (especially module/runner wording).
- Keep obsolete entries separate mentally; only non-`#~` entries are currently active.

