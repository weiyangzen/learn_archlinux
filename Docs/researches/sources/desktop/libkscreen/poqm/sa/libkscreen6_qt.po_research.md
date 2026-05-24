# Research: sources/desktop/libkscreen/poqm/sa/libkscreen6_qt.po

Source group: `group-011509-4a9c0e7ca7fb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/libkscreen/poqm/sa/libkscreen6_qt.po`

### Purpose
Sanskrit (`Language: sa`) Qt-context PO catalog for `libkscreen6_qt`, translating user-facing backend error messages emitted by LibKScreen config operations.

### Important symbols / configuration
- Header metadata:
  - `Language-Team: Sanskrit <kde-i18n-doc@kde.org>`
  - `X-Qt-Contexts: true` (context-aware Qt translation lookup)
  - `Plural-Forms: nplurals=2; plural=(n>1);`
  - `X-Generator: Poedit 3.3.2`
- Context-bound message keys (`msgctxt`) indicate exact call sites/classes:
  - `KScreen::GetConfigOperationPrivate|`
  - `KScreen::SetConfigOperationPrivate|`
- Translated error strings cover:
  - backend preparation failure
  - request serialization failure
  - backend response deserialization failure
  - backend invalidation

### Dependencies
- Consumed by KDE/Qt i18n stack (gettext/PO workflow plus Qt context handling).
- Bound to source references in:
  - `getconfigoperation.cpp`
  - `setconfigoperation.cpp`
- Effective only when runtime locale selects Sanskrit and translation assets are installed.

### Integration role
Provides localized diagnostics for screen configuration workflows (read/apply config). It improves operator/user comprehension when backend IPC/serialization steps fail.

### Risks
- Terminology quality risk: highly technical concepts (“serialize/deserialize/backend invalidated”) may be linguistically correct but potentially unclear to users.
- Drift risk: if source `msgid` text changes upstream, entries become stale/fuzzy and may silently fall back to English.
- Context sensitivity: wrong/removed `msgctxt` breaks lookup even if `msgid` matches.

### Study notes
- This file is purely localization data; no executable logic.
- Audit priority should be consistency of technical vocabulary across KDE Sanskrit catalogs.
- For regression checks, verify each referenced error path still maps to identical `msgid`+`msgctxt` in current LibKScreen sources.

