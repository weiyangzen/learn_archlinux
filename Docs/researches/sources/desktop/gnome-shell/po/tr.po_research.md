# Research: sources/desktop/gnome-shell/po/tr.po

Source group: `group-010295-b6fb8b6c5d8e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gnome-shell/po/tr.po`

**Purpose**
- Turkish (`tr`) gettext catalog for GNOME Shell and related subprojects (core shell UI, GDM/login flow, extensions app/tool, GVC audio strings).
- Maps English `msgid` strings to Turkish `msgstr` for runtime UI, dialogs, notifications, CLI help, and settings descriptions.

**Important symbols/configuration**
- Standard PO header fields define catalog identity and lifecycle: `Project-Id-Version`, bug URL, `POT-Creation-Date`, `PO-Revision-Date`, translator/team metadata.
- `Plural-Forms: nplurals=1; plural=0;` is critical for Turkish plural handling; all plural entries collapse to index `msgstr[0]`.
- Uses `msgctxt` to disambiguate same source text in different UI contexts (e.g., search result vs button vs menu).
- Contains formatter-sensitive entries: `#, javascript-format`, `#, c-format`, `#, no-c-format` and placeholders like `%s`, `%d`, `%H:%M`.
- Source references (`#:`) tie each message to concrete files (`js/...`, `src/...`, `.ui`, `.gschema.xml.in`, desktop/metainfo).

**Dependencies**
- gettext toolchain (`msgfmt`, PO parsing rules) and GNOME i18n build integration.
- Dependent on upstream source string stability across JS, C, XML schema/UI, and subprojects (`extensions-app`, `extensions-tool`, `gvc`).
- Runtime dependency on locale selection (`tr`) for loading compiled translations.

**Integration role**
- User-facing localization layer for GNOME Shell behavior: shell chrome, auth/network prompts, accessibility, screenshot/screencast UX, power/session dialogs, extensions management, and CLI command help.
- Also localizes searchable keyword lists (semicolon-delimited action synonyms), affecting discoverability in shell search.

**Risks**
- Placeholder mismatch or reordered format specifiers can cause runtime formatting errors or broken messages.
- Context drift: upstream `msgid` changes can leave outdated translations until PO sync/update.
- Terminology inconsistency (e.g., shell-specific terms) can reduce UX clarity across modules.
- Search keyword translations may underperform if synonyms are too narrow/awkward for real user queries.

**Study notes**
- High-impact review targets: security/auth prompts, destructive actions (power off/log out/remove extension), and time/limit notifications.
- Validate format-heavy lines (`%s/%d`, date/time patterns, `no-c-format` entries) before release.
- Track schema/help text carefully: these strings document behavior and are often long, nuanced, and regression-prone.

