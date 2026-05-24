# Research: sources/desktop/xdg-desktop-portal-kde/po/lt/xdg-desktop-portal-kde.po

Source group: `group-017708-db80befd8318`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/xdg-desktop-portal-kde/po/lt/xdg-desktop-portal-kde.po`

**Purpose**
- Lithuanian (`lt`) localization catalog for `xdg-desktop-portal-kde`.
- Provides translated UI/security prompts for portal flows: app chooser, file picker, screencast, remote desktop, input capture, USB access, wallpaper changes, shortcuts, screenshots, background activity.

**Important symbols and configuration**
- Standard PO header fields: `Project-Id-Version`, `POT-Creation-Date` (`2026-05-14`), `PO-Revision-Date` (`2026-05-16`), translator/team metadata.
- `Plural-Forms` is explicitly defined for Lithuanian with `nplurals=4`; pluralized strings use `msgid_plural` + `msgstr[0..3]`.
- Widespread `msgctxt` usage disambiguates same English source strings by UI role (`@title:window`, `@action:button`, etc.).
- KDE text formats are present: `kde-format` and `kde-kuit-format`; strings include structured tags like `<filename>`, `<application>`, `<interface>`, `<shortcut>`, `<command>`, `<nl/>`, `<emphasis>` that must be preserved.
- Contains obsolete history entries prefixed by `#~` and one marked `#, fuzzy` in obsolete block (not active at runtime but useful migration history).

**Dependencies**
- GNU gettext PO toolchain (`msgfmt`, merge/update workflows).
- KDE i18n extraction/format checks due to `kde-format`/KUIT markup.
- Runtime linkage to many C++/QML sources via references (`src/*.cpp`, `src/*.qml`), indicating where each string is consumed.

**Integration role**
- Acts as the Lithuanian language pack for permission/consent UX in KDE portal backend.
- Directly affects user trust and comprehension in high-sensitivity dialogs (remote control, screen sharing, user info sharing, device access).

**Risks**
- Placeholder/tag integrity risk: any mismatch in `%1/%2` or XML-like tags can break rendering or meaning.
- Plural-form correctness risk in security-facing prompts (`shortcuts`, `seconds`, stream counts).
- Terminology consistency risk across related permissions (`Allow`, `Approve`, `Deny`, `Forbid`) could alter perceived severity.
- Obsolete entries may hide translation drift if maintainers rely on old phrasing during updates.

**Study notes**
- Validate catalog mechanically with `msgfmt --check` and placeholder/tag QA before release.
- Review high-impact consent strings first (remote desktop, screencast, USB, input capture) for legal/security clarity.
- Track upstream string churn between POT and PO dates to ensure no newly added permission text remains untranslated.

