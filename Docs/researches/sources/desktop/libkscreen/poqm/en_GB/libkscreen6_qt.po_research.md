# Research: sources/desktop/libkscreen/poqm/en_GB/libkscreen6_qt.po

Source group: `group-011481-88327f9ec2dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/libkscreen/poqm/en_GB/libkscreen6_qt.po`

### Purpose
British English Qt-context PO catalog for `libkscreen6_qt`, localizing runtime/user-facing error strings emitted by KScreen config operations. In this file, translations are mostly identity mappings with UK spelling adjustments (`deserialize` → `deserialise`, `serialize` → `serialise`).

### Important symbols / configuration
- Header metadata:
  - `Language: en_GB`
  - `X-Qt-Contexts: true` (Qt context-aware lookup)
  - `Plural-Forms: nplurals=2; plural=n != 1;`
  - `X-Generator: Lokalize 21.12.3`
- Context-bound entries (`msgctxt`) tie strings to specific internal classes:
  - `KScreen::GetConfigOperationPrivate|`
  - `KScreen::SetConfigOperationPrivate|`
- Source anchors:
  - `getconfigoperation.cpp` lines 62/87/99
  - `setconfigoperation.cpp` lines 59/66/90

### Dependencies
- GNU gettext/PO tooling and KDE localization workflow.
- Qt/KLocalizedString-style context resolution (implied by `X-Qt-Contexts`).
- Upstream C++ message IDs in `getconfigoperation.cpp` and `setconfigoperation.cpp`.

### Integration role
This file provides locale-specific text for backend/config error paths in libkscreen. At runtime, when these operation failures occur, the i18n system resolves these `msgid` + `msgctxt` pairs to en_GB output.

### Risks
- `msgid` is key-sensitive: upstream wording changes can silently orphan translations.
- Context mismatches (`msgctxt`) can prevent lookup even if text matches.
- Minimal semantic change in en_GB means low translation risk, but spelling standardization must remain consistent with locale policy.

### Study notes
- Useful as a map of core failure modes in KScreen operations:
  - backend preparation failure
  - request serialization failure
  - backend response deserialization failure
  - backend invalidation
- For debugging localization issues, verify both source text and context, not just visible string content.

