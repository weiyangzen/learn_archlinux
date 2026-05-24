# Research: sources/desktop/systemsettings/po/pt_BR/systemsettings.po

Source group: `group-017622-72605832d0e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/systemsettings/po/pt_BR/systemsettings.po`

**Purpose**
- Brazilian Portuguese (`pt_BR`) gettext catalog for KDE System Settings / Info Center UI strings.
- Maps source `msgid` text to localized `msgstr` text used across app UI, QML pages, and runner descriptions.

**Important Symbols / Configuration**
- Standard PO metadata header:
  - `Project-Id-Version: systemsettings`
  - `POT-Creation-Date: 2026-04-25`
  - `PO-Revision-Date: 2026-01-28`
  - `Language: pt_BR`, `Content-Type: UTF-8`
  - `Plural-Forms: nplurals=2; plural=(n > 1);`
  - `X-Generator: Lokalize 25.12.1`
- Translation structure and semantics:
  - `msgctxt` used for disambiguation (e.g., search-no-results, button “Back” context).
  - `%1` placeholder-bearing strings must preserve substitution positions.
  - Source refs (`#: app/main.cpp:...`, `app/qml/...`) tie entries to exact code locations.
- Contains active entries plus obsolete historical entries prefixed with `#~`.

**Dependencies**
- Depends on KDE i18n/gettext tooling and runtime locale loading.
- Coupled to source strings in:
  - C++ files (`app/main.cpp`, `SettingsBase.cpp`, `ModuleView.cpp`, etc.)
  - QML UI files (`IntroPage.qml`, `CategoriesPage.qml`, etc.)
  - KRunner plugin (`runner/systemsettingsrunner.cpp`)

**Integration Role**
- Provides localized UI text for:
  - App identity (“System Settings”, “Info Center”), module actions, dialogs, prompts.
  - Navigation and search UX labels in QML.
  - Runner/module discovery descriptions.
- Used when locale is `pt_BR`; falls back to source language when entries are missing.

**Risks**
- Translation drift risk when source `msgid` changes after POT update.
- Placeholder/format risk (`%1`) if translator changes or drops tokens.
- Context-sensitive strings can be mistranslated if `msgctxt` is ignored.
- Obsolete (`#~`) entries can create maintenance noise and confusion during future updates.

**Study Notes**
- Track header date alignment (`POT-Creation-Date` vs `PO-Revision-Date`) to spot freshness.
- Prioritize QA on high-impact prompts/actions (apply/discard, relaunch, bug reporting).
- Validate plural behavior consistency with `Plural-Forms` in any future pluralized active entries.

