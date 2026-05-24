# Research: sources/desktop/xdg-desktop-portal-kde/po/ca@valencia/xdg-desktop-portal-kde.po

Source group: `group-017684-5f9d4fe4278c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/xdg-desktop-portal-kde/po/ca@valencia/xdg-desktop-portal-kde.po`

### Purpose
Catalan (Valencian, `ca@valencia`) gettext catalog for `xdg-desktop-portal-kde`, providing localized UI strings for portal permission dialogs and related flows (file chooser, screen sharing, remote desktop, shortcuts, USB, wallpaper, etc.).

### Important symbols/configuration
- PO header metadata:
  - `Project-Id-Version: xdg-desktop-portal-kde`
  - `POT-Creation-Date: 2026-05-14`
  - `PO-Revision-Date: 2026-05-14`
  - `Language: ca@valencia`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
  - `X-Generator: Lokalize 25.04.0`
- Translation structure uses:
  - `msgid`/`msgstr`
  - `msgctxt` for disambiguation
  - plural entries via `msgid_plural` + `msgstr[0/1]`
- Formatting flags:
  - `kde-format` and `kde-kuit-format` indicate KDE/KUIT markup-sensitive strings.
- Source references (`#: src/...`) map each string to C++/QML call sites.

### Dependencies
- GNU gettext PO pipeline.
- KDE i18n stack (KI18n/KLocalizedString, KUIT markup handling).
- Runtime consumers in `xdg-desktop-portal-kde` C++ and QML modules referenced in comments.

### Integration role
This file is the locale layer for user-facing consent/security UX in KDE portal backend. It directly affects clarity and trust in privileged operations (screen cast, remote control, input capture, background activity, USB access). Correct placeholders and markup preservation are critical because many strings include `%1/%2`, XML-like tags (`<application>`, `<shortcut>`, etc.), and markdown-like list markers.

### Risks
- Placeholder/markup integrity risk: mistranslating `%n` tokens or KUIT tags can break rendering or meaning.
- Explicit translator-note violations to review:
  - Some strings state "`'-' is Markdown, do not translate`", but translations use an en dash (`–`) instead of `-`.
- Quality/typo risk in individual entries (example appears suspicious: `finestram` in one string), which can reduce UX quality.
- Security UX risk: ambiguous wording in permission prompts can cause incorrect user decisions.

### Study notes
- Treat as data, not logic; review with i18n QA tools (`msgfmt --check`, KDE localization checks).
- Prioritize auditing:
  1. `%` placeholders and plural forms,
  2. KUIT/markup tag parity,
  3. translator-note constrained strings,
  4. high-impact permission dialogs (remote desktop/screencast/input capture).

