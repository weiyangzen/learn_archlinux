# Research: sources/desktop/systemsettings/po/se/systemsettings.po

Source group: `group-017628-922420bde952`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/systemsettings/po/se/systemsettings.po`

**Purpose**
- Northern Sami (`se`) gettext PO catalog for KDE `systemsettings` / `Info Center` UI strings.
- Maps English `msgid` source strings (from C++/QML/UI files) to localized `msgstr` values.

**Important Symbols / Configuration**
- Header metadata:
  - `Project-Id-Version: systemsettings`
  - `Language: se`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
  - `POT-Creation-Date: 2026-04-25`
  - Very old `PO-Revision-Date: 2007-12-24` (staleness signal).
- Localization markers:
  - `#, kde-format` indicates KDE i18n formatting expectations.
  - `msgctxt` used for disambiguation (e.g., translator identity, UI action context).
- Source references (`#: app/main.cpp:...`, `app/qml/...`) tie entries to upstream code locations.

**Dependencies**
- GNU gettext PO tooling and KDE localization pipeline (`ki18n`/`kde-format` conventions).
- Consumes strings extracted from C++ (`app/*.cpp`) and QML/UI files (`app/qml/*.qml`, `.ui`).

**Integration Role**
- Runtime UI localization layer for System Settings / Info Center when locale is Northern Sami.
- Covers app metadata, navigation text, prompts, actions, and runner descriptions.

**Risks / Gaps**
- Large number of empty `msgstr` entries indicates incomplete translation coverage.
- Header revision date (2007) vs POT date (2026) suggests catalog drift and likely outdated terminology.
- Potential UX inconsistency: mixed translated/untranslated UI text.
- Translator contact info may be stale.

**Study Notes**
- Prioritize untranslated high-visibility strings (`Apply Settings`, unsaved-changes dialog, navigation labels, search-empty state).
- Validate plural behavior against actual Northern Sami grammar requirements before bulk updates.
- Check whether this PO is still actively maintained or superseded by newer localization workflows in repo/tooling.

