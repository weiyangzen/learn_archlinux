# Research: sources/desktop/xdg-desktop-portal-kde/po/az/xdg-desktop-portal-kde.po

Source group: `group-017681-e0abd45e7ef0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/xdg-desktop-portal-kde/po/az/xdg-desktop-portal-kde.po`

**Purpose**
- Azerbaijani (`az`) localization catalog for `xdg-desktop-portal-kde` UI and permission dialogs.
- Provides translated strings for portal flows like app chooser, file picker, screen sharing/casting, remote desktop, USB access, input capture, wallpaper setting, and user info sharing.

**Important symbols / configuration**
- Standard GNU gettext PO structure: `msgid`, `msgstr`, `msgctxt`, plural blocks (`msgid_plural` + `msgstr[0/1]`).
- Header metadata shows:
  - `Language: az`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `POT-Creation-Date: 2026-05-14`
  - `PO-Revision-Date: 2022-08-24` (catalog is older than template).
- KDE-specific markers appear: `kde-format`, `kde-kuit-format` (rich text / UI markup-aware translations).
- Quality/state markers:
  - Many entries are `#, fuzzy` (needs review).
  - Many `msgstr ""` are untranslated.
  - Large `#~` obsolete section indicates removed/legacy strings retained for history.

**Dependencies**
- gettext tooling/runtime for PO/MO handling.
- KDE i18n pipeline (context-rich formatting and KUIT markup support).
- Lokalize is noted as the editing tool (`X-Generator`).

**Integration role**
- Bound to concrete source call sites (`src/*.cpp`, `src/*.qml`) via extracted string references.
- Used at runtime to localize permission/security prompts and action buttons in portal dialogs; missing entries likely fall back to source language.

**Risks**
- Staleness risk: template is from 2026, translation revision from 2022; likely incomplete coverage for newer features.
- Security/consent UX risk: untranslated or fuzzy strings in high-impact dialogs (remote control, screen sharing, USB/device access) may reduce user clarity.
- Markup/context risk: incorrect handling of KUIT tags (`<filename>`, `<application>`, `<shortcut>`, markdown-like list lines) can break readability or semantics.
- Pluralization correctness must be verified for Azerbaijani in shortcut/file/device count messages.

**Study notes**
- Prioritize review of empty/fuzzy strings in permission-related modules first (`remotedesktop*`, `screencast*`, `inputcapture*`, `UsbDialog.qml`, `userinfodialog*`).
- Validate context-sensitive entries (`msgctxt`) and markup-preserving translations.
- Compare current `.po` against latest `.pot` to quantify untranslated/new keys and obsolete carryover before cleanup.

