# Research: sources/desktop/xdg-desktop-portal-kde/po/ru/xdg-desktop-portal-kde.po

Source group: `group-017719-69817f7b60f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/xdg-desktop-portal-kde/po/ru/xdg-desktop-portal-kde.po`

### Purpose
Russian (`ru`) localization catalog for `xdg-desktop-portal-kde` UI and permission prompts. It maps English source strings (`msgid`) to Russian translations (`msgstr`) across portal dialogs (screen sharing, remote desktop, input capture, app chooser, file picker, USB, wallpaper, shortcuts, etc.).

### Important symbols / configuration
- PO header metadata:
  - `POT-Creation-Date: 2026-05-14`
  - `PO-Revision-Date: 2026-04-03`
  - `Language: ru`
  - `Plural-Forms: nplurals=4; ...` (Russian-specific plural rules)
  - `X-Generator: Lokalize 25.12.3`
- Context-sensitive keys:
  - `msgctxt` used heavily to disambiguate identical strings (button labels, window titles, tooltips).
- Markup-bearing strings:
  - KDE/KUIT tags like `<filename>`, `<application>`, `<interface>`, `<command>`, `<shortcut>`, `<nl/>`, `<emphasis>`.
  - Markdown-sensitive lines where `-` must remain (explicit translator notes in context).
- Pluralized entries:
  - Multiple `msgstr[0..3]` variants tied to Russian plural forms.

### Dependencies
- GNU gettext PO toolchain and KDE localization workflow.
- Runtime consumers in C++/QML (`src/*.cpp`, `src/*.qml`) via i18n calls.
- Correct behavior depends on placeholder/tag preservation and plural index correctness.

### Integration role
This file is the Russian language surface for security-sensitive consent UX in KDE portal flows:
- Permission grants/denials (remote control, input capture, USB, wallpaper, background activity).
- Screen/window sharing and screencast state messaging.
- File/app chooser and screenshot dialogs.
Errors here directly affect user comprehension of privacy/security actions.

### Risks
- `#, fuzzy` entries indicate potentially unreviewed translations (notably around input capture setup and restore option), increasing risk of semantic drift.
- One entry appears untranslated (`msgid` present, empty `msgstr` for `%1 will be able to manage input in the future.`), likely causing fallback to source language.
- Minor terminology inconsistencies may confuse users in high-stakes prompts (e.g., phrasing around capture/control privileges).
- Any broken placeholder/tag structure would cause runtime formatting issues.

### Study notes
- Prioritize audit of all `fuzzy` and empty `msgstr` entries first.
- Verify Russian plural outputs against real counts for shortcut/screenshot/screencast strings.
- Check security/consent dialogs for precise legal/UX meaning parity with English source.
- Preserve inline markup and Markdown bullets exactly during edits.
- Review obsolete (`#~`) history only for context; active catalog is non-obsolete entries.

