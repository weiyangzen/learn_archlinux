# Research: sources/desktop/xdg-desktop-portal-kde/po/zh_CN/xdg-desktop-portal-kde.po

Source group: `group-017731-72358564da48`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/xdg-desktop-portal-kde/po/zh_CN/xdg-desktop-portal-kde.po`

### Purpose
Chinese (Simplified) localization catalog for `xdg-desktop-portal-kde` UI and permission dialogs.  
It maps English `msgid` strings to `zh_CN` `msgstr` across portal flows like app chooser, file picker, screencast/remote desktop, global shortcuts, USB/device access, screenshot, wallpaper, and user info sharing.

### Important symbols and configuration
- PO header metadata:
  - `Project-Id-Version: kdeorg`
  - `POT-Creation-Date: 2026-05-14`
  - `PO-Revision-Date: 2024-04-22`
  - `Language: zh_CN`
  - `Plural-Forms: nplurals=1; plural=0;`
- Context controls:
  - `msgctxt` heavily used to disambiguate identical source strings.
  - `#, kde-format` / `#, kde-kuit-format` indicates KDE/Qt formatting expectations.
- Placeholder and markup-bearing strings:
  - Positional args `%1`, `%2`
  - KUIT tags like `<filename>`, `<application>`, `<interface>`, `<command>`, `<shortcut>`, `<emphasis>`, `<nl/>`
  - Translator notes include “`-` is Markdown, do not translate”.

### Dependencies
- KDE i18n/gettext toolchain (`.po` compiled to runtime catalogs).
- Source callsites in C++ and QML referenced by `#:` comments (e.g., `src/*.cpp`, `src/*.qml`).
- Runtime string formatting from Qt/KDE frameworks (placeholder substitution and KUIT rendering).

### Integration role
Acts as the locale layer for portal permission UX and security prompts.  
Correctness here directly affects user trust and consent clarity in high-sensitivity operations (screen sharing, input capture, remote control, device access).

### Risks
- Staleness risk: template date (`2026-05-14`) is newer than translation revision (`2024-04-22`), suggesting potentially untranslated/fuzzy/new strings.
- High breakage risk if placeholders or KUIT tags are altered or dropped.
- Security-UX risk: inaccurate wording in allow/deny dialogs can mislead user consent decisions.
- Terminology consistency risk across related actions (`Share`, `Screen casting`, `Remote Control`, `Input Capture`) in mixed C++/QML surfaces.

### Study notes
- Prioritize QA for strings with placeholders and rich tags.
- Verify plural-handling assumptions for Chinese (`nplurals=1`) on all pluralized entries.
- Spot-check sensitive prompts (remote desktop/input control/background activity) for precision and tone consistency.
- Compare this locale against latest POT to identify missing or outdated entries before release.

