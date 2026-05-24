# Research: sources/desktop/xdg-desktop-portal-kde/po/cs/xdg-desktop-portal-kde.po

Source group: `group-017685-81cb7d2758bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/xdg-desktop-portal-kde/po/cs/xdg-desktop-portal-kde.po`

### Purpose
Czech (`cs`) localization catalog for `xdg-desktop-portal-kde`. It maps English UI/source strings (`msgid`) to Czech translations (`msgstr`) for user-facing permission dialogs and portal workflows.

### Important Symbols / Configuration
- PO header metadata:
  - `Language: cs`
  - `Plural-Forms: nplurals=3; plural=(n==1) ? 0 : (n>=2 && n<=4) ? 1 : 2;`
  - `POT-Creation-Date: 2026-05-14`
  - `PO-Revision-Date: 2026-05-21`
- Translator identity contexts:
  - `msgctxt "NAME OF TRANSLATORS"`
  - `msgctxt "EMAIL OF TRANSLATORS"`
- Extensive use of translation contexts (`msgctxt`) to disambiguate UI text (buttons, titles, tooltips, notifications).
- Pluralized entries use `msgid_plural` + `msgstr[0..2]`, consistent with Czech plural rules.

### Dependencies
- GNU gettext PO format and KDE i18n tooling.
- Strings are sourced from C++/QML components (via references like `src/*.cpp`, `src/*.qml`).
- Uses KDE formatting markers:
  - `kde-format`, `kde-kuit-format`
  - Inline semantic tags (`<filename>`, `<application>`, `<shortcut>`, `<command>`, `<emphasis>`, `<nl/>`).

### Integration Role
This file is part of the localization layer for portal UX in KDE/Wayland environments, covering:
- App chooser and file picker flows
- Screen sharing / screencast / remote desktop prompts
- Input capture and global shortcuts permissions
- USB access, wallpaper setting, user info sharing
- Region selection overlays and status/notification strings

It directly affects trust/safety UX because these dialogs present security-sensitive consent choices.

### Risks
- Placeholder/tag integrity risk: broken `%1/%2` substitutions or malformed KUIT tags can cause runtime display issues.
- Context-sensitive mistranslations can invert user decisions (e.g., `Allow`/`Deny`, `Forbid Anyway`).
- Terminology consistency risk across related prompts (screen sharing vs remote control vs input capture).
- Some phrasing appears stylistically uneven/possibly awkward in Czech; even if valid, it may reduce clarity in high-stakes permission dialogs.

### Study Notes
- High-value review targets:
  - All permission-action verbs (`Allow`, `Deny`, `Approve`, `Forbid`).
  - Plural-heavy entries (`shortcuts`, `devices`, `streams`, `seconds`).
  - KUIT/Markdown hybrid lines where `-` must remain literal.
- Cross-check with upstream source references when auditing behavior-critical strings, especially in `remotedesktop*`, `screencast*`, `screenchooserdialog*`, `inputcapture*`.

