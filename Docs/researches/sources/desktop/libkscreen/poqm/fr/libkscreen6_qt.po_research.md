# Research: sources/desktop/libkscreen/poqm/fr/libkscreen6_qt.po

Source group: `group-011486-1c62c1a800da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/libkscreen/poqm/fr/libkscreen6_qt.po`

### Purpose
French Qt-context translation catalog for `libkscreen` runtime/user-facing error strings, specifically around configuration backend operations (`GetConfigOperationPrivate` and `SetConfigOperationPrivate`).

### Important Symbols / Configuration
- Header metadata:
  - `Project-Id-Version: libkscreen5_qt` (while file name is `libkscreen6_qt.po`)
  - `Language: fr`
  - `Plural-Forms: nplurals=2; plural=(n > 1);`
  - `X-Qt-Contexts: true` (context-aware lookup is enabled).
- Context-scoped message keys (`msgctxt`):
  - `KScreen::GetConfigOperationPrivate|`
  - `KScreen::SetConfigOperationPrivate|`
- Error message IDs translated:
  - `Failed to prepare backend`
  - `Failed to deserialize backend response`
  - `Backend invalidated`
  - `Failed to serialize request`

### Dependencies
- GNU gettext PO tooling and KDE localization workflow (`Lokalize` generator metadata present).
- Qt/KDE i18n runtime that resolves strings by `msgctxt + msgid`.
- Source coupling to:
  - `getconfigoperation.cpp`
  - `setconfigoperation.cpp`

### Integration Role
Provides localized diagnostic strings emitted by libkscreen backend config operations. It affects UI/log text quality for French users but not control flow or backend behavior.

### Risks
- **Version drift signal**: header says `libkscreen5_qt` while filename indicates `libkscreen6_qt`; may be harmless legacy metadata but worth validating in l10n pipeline.
- **Terminology consistency**: `backend` translated as `moteur`; could diverge from terminology used elsewhere in KDE French translations.
- **Context sensitivity**: with `X-Qt-Contexts: true`, any context mismatch in code breaks lookup even if `msgid` matches.

### Study Notes
- Cross-check the referenced C++ call sites to confirm these are surfaced to end users vs internal logs.
- Compare with other locale files (or KDE French glossary) to verify consistency for “backend”, “serialize/désérialiser”.
- Validate whether catalog merge/update scripts normalize the `Project-Id-Version` for libkscreen6.

