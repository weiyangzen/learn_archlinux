# Research: sources/desktop/systemsettings/po/lv/systemsettings.po

Source group: `group-017603-19170f713b90`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/systemsettings/po/lv/systemsettings.po`

**Purpose**
- Latvian (`lv`) gettext catalog for KDE System Settings / Info Center UI strings.
- Localizes runtime text from C++/QML sources (module labels, prompts, CLI help, runner descriptions, etc.).

**Important symbols and configuration**
- Header metadata defines catalog identity and tooling:
  - `Project-Id-Version: systemsettings`
  - `Language: lv`
  - `Plural-Forms: nplurals=3; plural=(n%10==1 && n%100!=11 ? 0 : n != 0 ? 1 : 2);`
  - `POT-Creation-Date: 2026-04-25`, `PO-Revision-Date: 2026-03-09`
  - `X-Generator: Lokalize 25.12.2`
- `msgctxt` is used for translator disambiguation (`NAME OF TRANSLATORS`, `@action:button`, etc.).
- Source references (`#: app/main.cpp:...`, `app/qml/...`) tie each string to code locations.
- `#~` entries are obsolete historical translations; `#, fuzzy` marks uncertain legacy entries there.

**Dependencies**
- GNU gettext PO format and KDE i18n extraction/merge pipeline (e.g., `xgettext`/`msgmerge`-style workflow).
- Consumed by KDE Frameworks localization runtime when loading `lv` translations.
- Indirectly depends on stability of source `msgid` keys from C++/QML.

**Integration role**
- User-facing language layer for System Settings and KRunner module search texts.
- Affects both desktop UI flows (buttons, dialogs, section names) and command/help output.
- Supports pluralization behavior for Latvian via the declared plural rule.

**Risks / quality flags**
- Date mismatch (`PO-Revision-Date` earlier than `POT-Creation-Date`) suggests catalog may lag template updates.
- Possible semantic translation issue: `msgid "System Information"` mapped to `msgstr "Sistēmas iestatījumi"` (looks like “System Settings,” not “System Information”).
- Runner text translation appears semantically off (`"system settings modules"` rendered as `"sistēmas izmaiņu moduļus"`).
- Obsolete fuzzy blocks are not active but indicate older uncertain translations that could reappear if strings are resurrected.

**Study notes**
- For validation, prioritize checking high-visibility navigation strings and runner/search descriptions.
- Run a PO QA pass (`msgfmt --check`, placeholder `%1` consistency checks, punctuation consistency with KDE style).
- Compare against neighboring locale quality for ambiguous terms like “Settings” vs “Information” to avoid terminology drift.

