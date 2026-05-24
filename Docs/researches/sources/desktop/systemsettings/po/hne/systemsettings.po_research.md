# Research: sources/desktop/systemsettings/po/hne/systemsettings.po

Source group: `group-017585-4268a195bd96`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/systemsettings/po/hne/systemsettings.po`

**Purpose**
- Gettext PO catalog for KDE System Settings / Info Center UI strings for locale `hne`.
- Maps English `msgid` strings to localized `msgstr` values, including UI text from C++, QML, and runner components.

**Important symbols / configuration**
- Header metadata:
  - `Project-Id-Version: systemsettings`
  - `POT-Creation-Date: 2026-04-25`
  - `PO-Revision-Date: 2009-01-27`
  - `Language: hne`
  - `Plural-Forms: nplurals=2; plural=(n!=1);`
- Uses `msgctxt` for disambiguation (e.g., translator identity, button/action contexts).
- Format flags:
  - `#, kde-format` indicates KDE i18n formatting expectations.
  - `#, fuzzy` marks uncertain/outdated translations.
  - `#~` marks obsolete/deleted entries retained as history.
- Positional placeholder usage appears (`%1`) and must be preserved in translations.

**Dependencies**
- GNU gettext PO tooling and KDE localization pipeline (Lokalize-compatible format).
- String extraction/source linkage from:
  - `app/*.cpp`
  - `app/qml/*.qml`
  - `runner/systemsettingsrunner.cpp`
- Depends on upstream POT/template updates for new/changed strings.

**Integration role**
- Provides locale-specific UI text when `hne` is active.
- Directly affects labels, dialogs, module descriptions, search/no-result messages, and action prompts.
- Empty `msgstr` entries imply fallback to source language at runtime.

**Risks**
- Very stale localization state: template date is 2026, but revision date is 2009.
- Many untranslated entries (`msgstr ""`) and fuzzy entries can degrade UX consistency.
- Potential terminology inconsistency (`System Settings`, `Info Center`, module/action names) due to partial translation.
- Header/comment mismatch risk: file comment says Hindi while locale is `hne`, which may indicate legacy metadata drift.

**Study notes**
- First-pass triage: prioritize untranslated high-frequency/critical UX strings (navigation, unsaved-changes prompts, apply/discard actions).
- Validate placeholder safety (`%1`) and plural correctness with `msgfmt --check`.
- Review fuzzy strings and either confirm/update or clear fuzzy markers.
- Reconcile metadata accuracy (`Language-Team`, translator info, revision timestamp) during maintenance.

