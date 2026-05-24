# Research: sources/desktop/xdg-desktop-portal-kde/po/zh_TW/xdg-desktop-portal-kde.po

Source group: `group-017732-73bc1f1df97d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/xdg-desktop-portal-kde/po/zh_TW/xdg-desktop-portal-kde.po`

- **Purpose**: Traditional Chinese (`zh_TW`) localization catalog for `xdg-desktop-portal-kde`, mapping UI/security prompt source strings (`msgid`) to translated strings (`msgstr`) across portal dialogs and notifications.
- **Important symbols/configuration**:
  - PO header metadata: `Project-Id-Version`, bug URL, `POT-Creation-Date: 2026-05-14`, `PO-Revision-Date: 2026-05-21`, translator/team fields.
  - Plural rule: `Plural-Forms: nplurals=1; plural=0;` (Chinese single plural form behavior).
  - Context and formatting markers: `msgctxt`, `#, kde-format`, `#, kde-kuit-format`.
  - Positional/template tokens and markup that must be preserved: `%1`, `%2`, `<filename>`, `<application>`, `<command>`, `<shortcut>`, `<nl/>`, markdown list prefixes (`" - ..."`).
  - Obsolete history entries marked `#~`, including one `#, fuzzy`, useful for translation evolution tracking.
- **Dependencies**:
  - Gettext PO pipeline and KDE i18n tooling (e.g., Lokalize generator metadata).
  - Direct coupling to source locations in `src/*.cpp` and `src/*.qml` via `#:` references.
  - Runtime formatting/rendering expectations from KDE/KUIT markup parsers.
- **Integration role**:
  - Supplies localized text for high-sensitivity portal flows: device access, global shortcuts, input capture, screen share/screencast, remote desktop, screenshot, USB, wallpaper, and user-info consent.
  - Supports both C++ and QML UI surfaces, including notification titles, button labels, warnings, and permission rationales.
- **Risks**:
  - **Placeholder/markup integrity risk**: any `%n` or tag mismatch can break UI output or produce unsafe/misleading prompts.
  - **Security UX risk**: subtle wording changes in allow/deny/background/remote-control strings can alter user consent decisions.
  - **Staleness risk**: obsolete (`#~`) strings indicate churn; untranslated/new strings could appear after POT updates.
  - **Quality risk**: one visible tab sequence in a translation (`擷取\t\t輸入事件`) may cause odd spacing in UI.
- **Study notes**:
  - Prioritize review of permission-critical phrasing (`Allow`, `Forbid`, `Approve`, remote-control/screen-capture warnings).
  - Verify strict parity between source and translation for placeholders/markup in every entry.
  - Track upstream string changes between POT creation and PO revision dates to catch drift quickly.
  - Keep an eye on consistency of terms for “share/stream/capture/remote control” across modules.

