# Research: sources/desktop/libkscreen/poqm/bg/libkscreen6_qt.po

Source group: `group-011476-abe1ff9488c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/libkscreen/poqm/bg/libkscreen6_qt.po`

### Purpose
Bulgarian (`bg`) Qt-context PO catalog for `libkscreen6`, translating backend-operation error strings shown by KScreen config/set operations.

### Important symbols / configuration
- Header metadata:
  - `Project-Id-Version: kf 6`
  - `Language: bg`
  - `X-Qt-Contexts: true` (context-aware Qt i18n entries)
  - `Plural-Forms: nplurals=2; plural=n != 1;`
  - `X-Generator: Lokalize 23.04.3`
- Contextual message keys (`msgctxt`) tie translations to specific private operation classes:
  - `KScreen::GetConfigOperationPrivate|`
  - `KScreen::SetConfigOperationPrivate|`
- Source-linked message IDs (from C++):
  - `Failed to prepare backend`
  - `Failed to deserialize backend response`
  - `Backend invalidated`
  - `Failed to serialize request`

### Dependencies
- Depends on gettext/PO tooling and KDE/Qt localization pipeline.
- Bound to string extraction from:
  - `getconfigoperation.cpp`
  - `setconfigoperation.cpp`
- Runtime dependency: exact `msgid` + `msgctxt` matching from compiled translation artifacts.

### Integration role
Provides localized error text for display/configuration workflow failures in libkscreen, improving user-facing diagnostics for Bulgarian users without changing backend logic.

### Risks
- Source string drift in C++ (msgid/context changes) can silently orphan translations.
- Two translated strings include a trailing space (`"Неуспешна подготовка на бекенда "`), which may cause minor UI spacing inconsistencies.
- Technical term consistency risk (`бекенд`, `невалидиран`) if glossary differs across KDE modules.

### Study notes
- This file is strictly localization data, not behavior/config logic.
- Useful for tracing user-visible errors back to operation stages:
  - backend preparation
  - request serialization
  - backend response deserialization
  - backend invalidation state

