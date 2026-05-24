# Research: sources/desktop/libkscreen/poqm/lt/libkscreen6_qt.po

Source group: `group-011499-b42cf4c329e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/libkscreen/poqm/lt/libkscreen6_qt.po`

### Purpose
Lithuanian (`lt`) Qt-context PO catalog for `libkscreen6_qt`, translating backend/config-operation error strings shown to users or logs in KScreen-related flows.

### Important symbols / configuration
- PO metadata:
  - `Language: lt`
  - `Plural-Forms: nplurals=4; ...` (Lithuanian plural rules)
  - `X-Qt-Contexts: true` (uses `msgctxt` scoped to Qt class/context)
  - `X-Generator: Poedit 3.8`
- Contextual message keys:
  - `KScreen::GetConfigOperationPrivate|`
    - “Failed to prepare backend”
    - “Failed to deserialize backend response”
    - “Backend invalidated”
  - `KScreen::SetConfigOperationPrivate|`
    - “Failed to prepare backend”
    - “Failed to serialize request”
    - “Failed to deserialize backend response”

### Dependencies
- Depends on gettext/PO tooling and Qt/KF i18n loading of compiled catalogs (`.mo/.qm` pipeline in project build/release).
- String origins reference C++ sources (`getconfigoperation.cpp`, `setconfigoperation.cpp`), so extraction/update depends on those files.

### Integration role
Provides localized error messaging for screen configuration get/set operations. It is a leaf localization asset: no control flow, but directly affects UX clarity when backend communication/serialization fails.

### Risks
- Terminology quality risk: repeated use of “vidinė pusė” for “backend” may be technically less precise/inconsistent with other KDE Lithuanian terms.
- Drift risk: if source English strings or contexts change, translations can become stale or fuzzy.
- Context-sensitive ambiguity: short error strings may need consistent translation across `GetConfigOperation` vs `SetConfigOperation`.

### Study notes
- Cross-check with other `libkscreen` locale files for term consistency (`backend`, `serialize`, `deserialize`).
- Verify whether these strings are user-facing dialogs vs logs; tone/formality may differ.
- If updating, keep `msgctxt` intact to avoid collisions across identical `msgid`s in different classes.

