# Research: sources/desktop/xdg-desktop-portal-kde/po/en_GB/xdg-desktop-portal-kde.po

Source group: `group-017689-7fe341434b77`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/xdg-desktop-portal-kde/po/en_GB/xdg-desktop-portal-kde.po`

- **Purpose:** British English localization catalog (`en_GB`) for `xdg-desktop-portal-kde`, covering permission dialogs and UX strings for portals (file chooser, screencast, remote desktop, input capture, USB, wallpaper, shortcuts, screenshots, etc.).
- **Key structure/symbols:** Standard GNU gettext PO format with `msgctxt`, `msgid`, `msgstr`, plural blocks (`msgid_plural` + `msgstr[0/1]`), source references (`#: src/...`), translator metadata, and obsolete history entries prefixed with `#~`.
- **Important configuration metadata:**
  - `POT-Creation-Date: 2026-05-14`
  - `PO-Revision-Date: 2024-11-23`
  - `Language: en_GB`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
  - `X-Generator: Lokalize 24.08.3`
- **Dependencies:** Consumed by KDE/Qt i18n stack (gettext/KLocalizedString flow) and tied to UI code in C++/QML (`src/*.cpp`, `src/*.qml`) including KUIT-marked strings (`kde-kuit-format`).
- **Integration role:** Supplies locale-specific UI text for portal permission/security prompts. Because en_GB is close to upstream English, many entries are identical, but this file still controls variant wording, punctuation, and any UK-specific phrasing.
- **Notable content signals:**
  - Several entries are marked `#, fuzzy` (needs translator review).
  - Multiple `msgstr` are empty (untranslated yet), especially newer strings (global shortcuts, remote desktop/screen sharing availability messages, USB/wallpaper/user info prompts).
  - Obsolete strings retained for history (`#~`) indicate prior wording/features and migration churn.
- **Risks:**
  - **Staleness:** PO revision predates POT update, so catalog likely lags new source strings.
  - **Quality drift:** Fuzzy entries can ship with outdated/incorrect wording.
  - **Formatting hazards:** Placeholders/tags (`%1`, `%2`, `<filename>`, `<application>`, `<shortcut>`, Markdown list markers) must remain structurally intact; translation mistakes can break rendering or meaning.
  - **Consistency gaps:** Mixed use of `…` vs `...`, capitalization (“Workspace”), and permission phrasing may create inconsistent UX if not normalized.
- **Study notes:**
  - Prioritize resolving fuzzy + empty entries first (security/permission dialogs have highest user impact).
  - Validate placeholder and markup parity per entry.
  - Diff against latest POT and regenerate merge (`msgmerge`) before translator pass.
  - Review pluralized shortcut/device prompts for correct singular/plural behavior in runtime UI.

