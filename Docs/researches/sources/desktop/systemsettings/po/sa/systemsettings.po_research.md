# Research: sources/desktop/systemsettings/po/sa/systemsettings.po

Source group: `group-017627-d29654441f68`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/systemsettings/po/sa/systemsettings.po`

- **Purpose**
  - Sanskrit (`sa`) localization catalog for KDE `systemsettings`/`Info Center` UI strings.
  - Maps source `msgid` text from C++/QML/UI files to translated `msgstr` values.

- **Important Symbols / Configuration**
  - Header metadata: `Project-Id-Version: systemsettings`, `POT-Creation-Date: 2026-04-25`, `PO-Revision-Date: 2024-12-24`, translator/team fields.
  - Plural rule: `Plural-Forms: nplurals=2; plural=(n>2);`.
  - `msgctxt` used for disambiguation (e.g., translator identity, UI action context).
  - Source references (`#:`) point to integration points like `app/main.cpp`, `app/ModuleView.cpp`, `app/qml/*.qml`, `runner/systemsettingsrunner.cpp`.

- **Dependencies**
  - GNU gettext PO toolchain and KDE i18n extraction/merge workflow.
  - Runtime consumers: KDE Frameworks/Qt translation loading for `systemsettings`.
  - Depends on stable source keys (`msgid` + optional `msgctxt`) from upstream code.

- **Integration Role**
  - Supplies localized labels/messages for app identity, module navigation, settings actions, confirmation dialogs, and KRunner description strings.
  - Supports both System Settings and Info Center naming paths in the same catalog.

- **Risks / Quality Concerns**
  - Some entries are untranslated (`msgstr ""`), notably:
    - `Scrollable area`
    - `Back`
  - Mixed translation quality is visible in a few strings (awkward phrasing/punctuation), which can reduce UX clarity.
  - If source strings change after `POT-Creation-Date`, stale translations may appear until catalog sync.

- **Study Notes**
  - Prioritize filling empty `msgstr` entries first (user-visible navigation/accessibility text).
  - Review high-frequency action strings (`Apply Settings`, `Back`, search/no-results text) for linguistic consistency.
  - Validate plural rule suitability for Sanskrit in the project’s i18n policy before mass updates.

