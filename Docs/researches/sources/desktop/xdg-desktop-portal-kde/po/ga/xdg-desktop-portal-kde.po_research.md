# Research: sources/desktop/xdg-desktop-portal-kde/po/ga/xdg-desktop-portal-kde.po

Source group: `group-017696-e6c02fa8dda7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/xdg-desktop-portal-kde/po/ga/xdg-desktop-portal-kde.po`

**Purpose**
- Irish Gaelic (`ga`) localization catalog for `xdg-desktop-portal-kde`.
- Provides UI strings for permission/security dialogs and flows: app chooser, screen cast, remote desktop, input capture, USB access, screenshots, wallpaper, shortcuts, file picker, etc.

**Important symbols / configuration**
- Standard gettext PO header fields are present (`Project-Id-Version`, bug URL, POT creation date, language/team metadata).
- `Language: ga` and `Plural-Forms: nplurals=5; ...` define Irish plural behavior.
- Extensive use of context metadata (`msgctxt`) and KDE formatting flags (`kde-format`, `kde-kuit-format`) to disambiguate UI intent and preserve markup placeholders.
- Source references (`#: src/...`) map each string to C++/QML origin, useful for tracing behavior.

**Dependencies**
- Gettext tooling (`msgfmt`, PO lifecycle with POT updates).
- KDE i18n stack (KI18n/KUIT formatting and context-aware translation extraction).
- Runtime consumers are mixed C++ and QML UI components in `xdg-desktop-portal-kde`.

**Integration role**
- Sits between extracted source strings and user-visible portal prompts.
- High impact on trust UX: many strings are authorization/security prompts where translation clarity directly affects consent quality.

**Risks / quality concerns**
- File appears largely untranslated (`msgstr ""` across entries), so Gaelic users may see fallback language.
- Plural handling needs validation: header declares 5 plural forms; sampled plural entries show only `msgstr[0]` and `msgstr[1]` in this excerpt, which may be inconsistent unless the full file contains additional indices.
- Placeholder/markup fidelity is critical (`%1`, `%2`, `<filename>`, `<application>`, `<shortcut>`, Markdown list markers); mistranslation can break UI rendering or meaning.

**Study notes**
- Run gettext validation (`msgfmt --check`) specifically for plural-form completeness and placeholder consistency.
- Prioritize translating security-critical flows first (remote control, screen sharing, input capture, background permissions).
- When translating, preserve `msgctxt` intent and all inline markup/tokens exactly.

