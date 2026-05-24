# Research: sources/desktop/xdg-desktop-portal-kde/po/gl/xdg-desktop-portal-kde.po

Source group: `group-017697-2682f7ba35fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/xdg-desktop-portal-kde/po/gl/xdg-desktop-portal-kde.po`

- **Purpose:** Galician (`gl`) gettext catalog for `xdg-desktop-portal-kde`, translating portal UI/permission prompts (screen sharing, remote desktop, input capture, file chooser, shortcuts, USB, wallpaper, user info).
- **Important symbols/configuration:** Uses standard PO headers (`POT-Creation-Date: 2026-05-14`, `PO-Revision-Date: 2025-06-21`, `Plural-Forms: nplurals=2; plural=n != 1;`), contextual keys via `msgctxt`, plural handling via `msgid_plural` + indexed `msgstr[n]`, KDE formatting flags (`kde-format`, `kde-kuit-format`), and source references (`src/*.cpp`, `src/*.qml`).
- **Dependencies:** Gettext PO pipeline, KDE i18n tooling (e.g., Lokalize), and upstream portal source strings. Correct rendering depends on preserving placeholders (`%1`, `%2`) and inline markup/tags (`<filename>`, `<command>`, `<application>`, `<shortcut>`, Markdown list markers).
- **Integration role:** Provides end-user language for high-trust permission dialogs and notifications in the KDE portal service; directly affects consent clarity for capabilities like screen capture, remote control, and background execution.
- **Risks:** Multiple `#, fuzzy` entries and several empty `msgstr` values indicate incomplete/outdated localization; English fallback or ambiguous text likely. Header dates suggest template is newer than translation revision. Security-sensitive prompts are present, so mistranslation or placeholder/tag damage could miscommunicate granted privileges. Obsolete `#~` entries show churn and potential maintenance noise.
- **Study notes:** Prioritize review of fuzzy/empty entries in remote desktop, screencast availability, input capture setup, outputs/screen-sharing labels, USB/user-info/wallpaper dialogs. Validate with `msgfmt --check`-style placeholder/markup checks and consistency pass for terminology across “share/control/allow/deny/restore”.

