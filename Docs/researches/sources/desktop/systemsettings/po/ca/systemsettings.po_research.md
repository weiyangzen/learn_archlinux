# Research: sources/desktop/systemsettings/po/ca/systemsettings.po

Source group: `group-017560-13f0a90c678e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/systemsettings/po/ca/systemsettings.po`

- **Purpose**
  - Catalan (`ca`) localization catalog for KDE `systemsettings` / `Info Center` UI and runner strings.
  - Maps source `msgid` strings to Catalan `msgstr` values for app UI, QML labels, CLI/help text, and module interaction prompts.

- **Important symbols/configuration**
  - Header metadata: `Project-Id-Version: systemsettings`, `Language: ca`, `Content-Type: UTF-8`, `X-Generator: Lokalize 25.04.0`.
  - Plural rule: `Plural-Forms: nplurals=2; plural=n != 1;` (Catalan singular/plural behavior).
  - Accelerator marker: `X-Accelerator-Marker: &` (keyboard mnemonic handling).
  - Context usage via `msgctxt` (e.g., translator identity fields, search-no-results text, back button action), which disambiguates same text in different UI roles.
  - Source mapping comments (`#: app/main.cpp:...`, `app/qml/...`, `runner/...`) tie entries to code locations.

- **Dependencies**
  - GNU gettext-style PO pipeline and KDE i18n tooling (`kde-format`, Lokalize workflow).
  - Upstream POT template lifecycle (`POT-Creation-Date: 2026-04-25`) and translation update cycle (`PO-Revision-Date: 2026-01-28`).
  - Runtime consumers: C++ and QML components in `app/*`, plus KRunner integration in `runner/systemsettingsrunner.cpp`.

- **Integration role**
  - Provides localized UX for major flows: app naming (`System Settings`, `Info Center`), module launch/relaunch messaging, unsaved-changes confirmation, sidebar/category navigation, bug-report action, and search/runner descriptions.
  - Supports both graphical shell text and command/argument help text (`List all possible modules`, `Configuration module to open`, etc.).

- **Risks**
  - Temporal mismatch risk: PO revision date predates shown POT creation date; potential untranslated/new strings may exist outside this excerpt.
  - Terminology consistency risk across related KDE modules (`System Settings`, `Info Center`, “settings/arranjament” wording) if glossary isn’t centrally enforced.
  - Mnemonic/access-key conflicts can occur when translated strings introduce duplicate `&` accelerators in shared dialogs.
  - Context-sensitive strings (`msgctxt`) can break if context keys change upstream.

- **Study notes**
  - Verify completion/fuzzy status in full file (not visible in excerpt) before assuming runtime coverage.
  - Cross-check runner and QML entries first during regression review; they are user-facing and frequently touched.
  - Keep an eye on strings tied to behavioral prompts (apply/discard/reset), since mistranslation here impacts destructive-action clarity.

