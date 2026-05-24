# Research: sources/desktop/xdg-desktop-portal-kde/po/tr/xdg-desktop-portal-kde.po

Source group: `group-017729-30eb4e592a5c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/xdg-desktop-portal-kde/po/tr/xdg-desktop-portal-kde.po`

- **Purpose:** Turkish localization catalog for `xdg-desktop-portal-kde`, covering portal permission dialogs and related UI across app chooser, file picker, screencast/remote desktop, global shortcuts, input capture, screenshots, USB, wallpaper, and user info flows.
- **Important symbols/configuration:** Standard GNU gettext PO header (`Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, translator/team metadata), `Language: tr`, and `Plural-Forms: nplurals=2; plural=(n > 1);` (critical for Turkish plural handling). Uses `msgctxt` heavily to disambiguate identical English strings by UI role.
- **Formatting-sensitive content:** Contains KDE/KUIT markup (`<filename>`, `<application>`, `<interface>`, `<shortcut>`, `<command>`, `<nl/>`, `<emphasis>`, markdown list lines with ` - ...`). These must remain structurally identical to source strings.
- **Dependencies:** Runtime depends on KDE i18n/gettext loading this catalog; source references (`src/*.cpp`, `src/*.qml`) indicate direct binding to portal frontend/backend components. Also depends on Lokalize-style workflow and KDE translation tooling conventions.
- **Integration role:** Acts as the user-facing language layer for security/privacy prompts in portal mediation, where clarity directly affects consent decisions (screen share, remote control, persistent permissions, background running).
- **Risks:** Translation drift from upstream string changes; broken placeholders or markup causing rendering/runtime issues; context mistakes leading to wrong wording in high-stakes permission prompts; plural edge cases if `%1` counts are mishandled.
- **Study notes:** Obsolete entries (`#~`) show historical UI/wording evolution and can help trace behavior changes. For future review, prioritize consistency of terms like “paylaş”, “izin”, “uzaktan denetim”, and verify all `%1/%2` and KUIT tags match source exactly.

