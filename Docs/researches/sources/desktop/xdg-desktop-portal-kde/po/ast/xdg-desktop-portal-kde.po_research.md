# Research: sources/desktop/xdg-desktop-portal-kde/po/ast/xdg-desktop-portal-kde.po

Source group: `group-017680-6d9d7b8a31b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/xdg-desktop-portal-kde/po/ast/xdg-desktop-portal-kde.po`

### Purpose
Asturian (`Language: ast`) gettext catalog for `xdg-desktop-portal-kde`, providing localized UI strings for portal permission dialogs and related flows (screen share, remote desktop, file/app chooser, USB, screenshots, wallpaper, shortcuts, input capture, background activity).

### Important symbols/configuration
- PO header metadata:
  - `Project-Id-Version: xdg-desktop-portal-kde`
  - `POT-Creation-Date: 2026-05-14`
  - `PO-Revision-Date: 2023-11-11` (older than template)
  - `Plural-Forms: nplurals=2; plural=n != 1;`
- Contextualized keys via `msgctxt` (critical for disambiguating identical English source text).
- KDE formatting markers:
  - `kde-format`, `kde-kuit-format` (rich text tags like `<application>`, `<filename>`, `<shortcut>`, `<nl/>`, `<emphasis>` must remain structurally valid).
- Translation state markers:
  - Many `msgstr ""` entries are untranslated.
  - Multiple `#, fuzzy` entries indicate approximate/outdated translations.
  - `#~` obsolete entries retain removed historical strings.

### Dependencies
- GNU gettext PO toolchain for extraction/merge/compile.
- KDE i18n stack (KI18n/KLocalizedString) consuming these keys from C++ and QML source paths listed in references.
- Source string stability in portal modules (`src/*.cpp`, `src/*.qml`): msgid changes require PO refresh.

### Integration role
This file is the Asturian localization layer for security- and privacy-facing portal UX. It influences user consent clarity in high-impact prompts (remote control, screen casting, persistent background execution, input capture, USB access). Missing translations fall back to source language, reducing locale completeness.

### Risks
- Coverage gap: numerous untranslated strings in newly added features since 2023.
- `fuzzy` entries may no longer match current semantics (e.g., Discover/app-store wording, remote desktop labels).
- Security UX risk: mistranslation or ambiguity in privilege/consent text can cause incorrect user decisions.
- Markup risk: incorrect handling of KUIT/XML-like tags can break rendering or produce malformed text.

### Study notes
- Prioritize translating consent/privilege prompts first (remote desktop, screen share, input capture, USB, user info).
- Resolve all `fuzzy` entries with current msgid meaning, then remove fuzzy flags.
- Validate pluralized entries and `%1/%2` placeholder integrity.
- Run gettext/KDE l10n checks (`msgfmt --check` or project l10n CI) to catch format/tag issues.
- Re-sync with latest POT regularly; header dates suggest lag between template updates and Asturian review.

