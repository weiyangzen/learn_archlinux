# Research: sources/desktop/systemsettings/po/si/systemsettings.po

Source group: `group-017629-27a93fd577e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/systemsettings/po/si/systemsettings.po`

**Purpose**
- Sinhala (`si`) gettext catalog for KDE `systemsettings` / `Info Center` UI strings.
- Maps source `msgid` text to localized `msgstr` values used at runtime in Qt/KDE i18n.

**Important symbols and configuration**
- Header metadata:
  - `Project-Id-Version: systemsettings`
  - `POT-Creation-Date: 2026-04-25`
  - `PO-Revision-Date: 2009-02-22` (very old vs template date)
  - `Language: si`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Translator identity contexts:
  - `msgctxt "NAME OF TRANSLATORS"` / `"EMAIL OF TRANSLATORS"`.
- KDE formatting markers:
  - `#, kde-format` on entries indicates KDE i18n formatting expectations.
- Source linkage via references like:
  - `app/main.cpp`, `app/ModuleView.cpp`, `app/qml/*.qml`, `runner/systemsettingsrunner.cpp`.

**Dependencies**
- GNU gettext PO pipeline (`msgid`/`msgstr`, fuzzy/obsolete semantics).
- KDE/Qt localization system consuming this PO (likely via compiled `.mo`/KDE catalogs).
- String extraction from C++ and QML sources referenced in comments.

**Integration role**
- Provides localized UI text across multiple product surfaces:
  - App shell (`System Settings`, `Info Center`)
  - Module pages and unsaved-changes dialogs
  - QML navigation/search labels
  - Runner descriptions.
- Obsolete (`#~`) entries preserve historical strings but are not active in current runtime catalogs.

**Risks / quality concerns**
- Large number of untranslated entries (`msgstr ""`) means fallback to English in many UI areas.
- `fuzzy` entries indicate uncertain mappings; at least one appears semantically wrong (`"Apply Settings"` mapped to Sinhala for `"System Settings"`).
- Staleness risk: revision timestamp (2009) is far behind 2026 template, likely missing modern UI coverage.
- Mixed active and obsolete legacy strings can confuse maintenance if not periodically cleaned.

**Study notes**
- Prioritize review of empty and fuzzy entries first; they affect visible UX immediately.
- Verify placeholders and interpolation safety for `%1` strings (`ExternalAppModule` messages).
- Check context-sensitive strings (`msgctxt`) carefully; identical English text may need different Sinhala translations by context.
- Cross-check active strings against referenced source files to ensure terminology consistency between System Settings and Info Center modes.

