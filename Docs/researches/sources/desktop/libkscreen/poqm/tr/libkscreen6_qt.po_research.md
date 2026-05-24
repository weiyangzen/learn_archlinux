# Research: sources/desktop/libkscreen/poqm/tr/libkscreen6_qt.po

Source group: `group-011514-5dac7ab66e46`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/libkscreen/poqm/tr/libkscreen6_qt.po`

### Purpose
Turkish localization catalog for `libkscreen6_qt`, mapping runtime/user-facing error strings from KScreen config operations to Turkish via gettext/Qt PO tooling.

### Important symbols and configuration
- Header metadata:
  - `PO-Revision-Date: 2025-03-18`
  - `Language: tr`
  - `X-Qt-Contexts: true` (context-aware Qt translation lookup)
  - `Plural-Forms: nplurals=2; plural=(n > 1);`
  - `X-Generator: Lokalize 25.07.70`
- Context-scoped msgids:
  - `KScreen::GetConfigOperationPrivate|`
  - `KScreen::SetConfigOperationPrivate|`
- Key translated error messages:
  - Backend preparation failure
  - Request serialization failure
  - Backend response deserialization failure
  - Backend invalidation

### Dependencies
- Depends on gettext PO infrastructure and Qt/KDE i18n loading at runtime.
- String keys are coupled to source locations (`getconfigoperation.cpp`, `setconfigoperation.cpp`) and exact `msgctxt` + `msgid` matching.

### Integration role
Provides localized diagnostics for display/config apply flows in KScreen. If loaded correctly, Turkish users see translated backend/serialization error paths instead of English defaults.

### Risks
- Translation quality risk: `deserialize` is translated as `paralelleştirilemedi` (parallelized) in two entries, which appears semantically mismatched and may mislead users.
- Key fragility: any upstream `msgid`/`msgctxt` change invalidates lookup until PO is updated.
- Operational ambiguity: low-level backend errors remain terse; localization cannot add missing technical detail from source.

### Study notes
- Cross-check Turkish terminology consistency for:
  - `serialize` (`serileştirilemedi`) vs `deserialize` (likely should not mirror “parallelize” wording).
- Verify whether these strings are surfaced in GUI dialogs, logs, or both, to assess end-user impact of wording quality.
- Track alongside upstream source changes in `getconfigoperation.cpp`/`setconfigoperation.cpp` to prevent stale entries.

