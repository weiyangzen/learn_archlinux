# Research: sources/desktop/systemsettings/po/eo/systemsettings.po

Source group: `group-017570-b4315ae902cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/systemsettings/po/eo/systemsettings.po`

### Purpose
Esperanto localization catalog (`.po`) for KDE System Settings / Info Center UI text. It maps English source strings (`msgid`) to Esperanto (`msgstr`) for app UI, QML labels, CLI/help text, dialog prompts, and runner descriptions.

### Important symbols and configuration
- Header metadata:
  - `Project-Id-Version: systemsettings`
  - `POT-Creation-Date: 2026-04-25`
  - `PO-Revision-Date: 2024-08-22`
  - `Language: eo`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
- Translator attribution via `msgctxt`:
  - `"NAME OF TRANSLATORS"`, `"EMAIL OF TRANSLATORS"`
- Context-aware entries:
  - `msgctxt` used for disambiguation (e.g., search-no-result message, button semantics, option description).
- Source references (`#: app/...`) tie each string to C++/QML locations for traceability.

### Dependencies
- GNU gettext PO tooling and KDE i18n pipeline (e.g., extraction from source `.cpp/.qml/.ui` into POT, merge back to PO).
- Runtime consumers: System Settings app modules and KRunner integration (`runner/systemsettingsrunner.cpp`).
- Formatting dependency: `%1` placeholder and escaped newlines must remain structurally valid.

### Integration role
- Provides localized UX across:
  - App identity/description (“System Settings”, “Info Center”)
  - Navigation/actions (“Show menu”, “Back”, “Apply Settings”)
  - Change/discard confirmation dialogs
  - Discoverability text in runner search integration
- Acts as one locale-specific asset among many under `po/<lang>/`.

### Risks / quality observations
- Untranslated entries detected (`msgstr ""`), likely fallback to English at runtime:
  - `@info:whatsthis` “Scrollable area”
  - `@action:button go back` “Back”
  - `@option:check ...` “Show Inapplicable Pages”
- Temporal mismatch:
  - Template date (2026-04-25) is newer than PO revision date (2024-08-22), suggesting potential untranslated/new strings.
- Terminology consistency risk:
  - Esperanto choices like “meto/agordo/modulo” should be checked for consistency across KDE locale files.

### Study notes
- Verify placeholder safety (`%1`) and multiline prompt integrity.
- Run localization QA (`msgfmt --check`) and translation coverage checks after POT updates.
- Prioritize filling currently empty `msgstr` entries and reconciling with latest upstream POT changes.

