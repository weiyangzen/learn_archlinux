# Research: sources/desktop/xdg-desktop-portal-kde/po/pt/xdg-desktop-portal-kde.po

Source group: `group-017716-7d39e4f41d88`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/xdg-desktop-portal-kde/po/pt/xdg-desktop-portal-kde.po`

**Purpose**
Portuguese (`pt`) localization catalog for `xdg-desktop-portal-kde`, mapping UI/security prompt strings from C++/QML sources to translated text used at runtime.

**Important symbols/configuration**
- PO header metadata:
  - `Project-Id-Version: xdg-desktop-portal-kde`
  - `Language: pt`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
  - `POT-Creation-Date: 2026-05-14` vs `PO-Revision-Date: 2023-01-19` (catalog appears behind template updates).
- Uses contextual disambiguation heavily via `msgctxt` (`@title:window`, `@action:button`, etc.).
- Includes KDE/KUIT formatted strings (`kde-kuit-format`) with semantic tags like `<application>`, `<filename>`, `<shortcut>`, `<interface>`, `<command>`, `<nl/>`, `<emphasis>`.
- Contains pluralized entries (`msgid_plural` + `msgstr[0/1]`).

**Dependencies**
- GNU gettext PO workflow (msgid/msgstr, fuzzy markers, obsolete `#~` entries).
- KDE i18n/KI18n extraction and formatting conventions (`kde-format`, `kde-kuit-format`).
- Source coupling to many portal components (app chooser, screencast, remote desktop, input capture, screenshots, USB, wallpaper, background, shortcuts).

**Integration role**
- Feeds localized consent/security dialogs and action labels for sensitive portal flows (screen sharing, remote control, input capture, USB access, user info sharing).
- Affects both desktop C++ dialogs and QML UI surfaces; untranslated keys likely fall back to source language.

**Risks**
- Many `msgstr ""` untranslated entries and several `#, fuzzy` entries can degrade UX consistency in Portuguese.
- Security/permission prompts with missing translations may reduce user comprehension in high-stakes consent decisions.
- KUIT/placeholder integrity risk: translators must preserve markup/variables (`%1`, `%2`, tags); mistakes can break rendering or meaning.
- Stale revision date suggests potential drift from current strings and terminology.

**Study notes**
- Prioritize completing untranslated and fuzzy strings in permission-critical dialogs first (`RemoteDesktop`, `ScreenCast`, `InputCapture`, `USB`, `Wallpaper`, `GlobalShortcuts`).
- Validate plural and context-specific wording for natural PT-PT phrasing.
- Check all strings with translator instructions like “`-` is Markdown, do not translate” and tag-bearing KUIT messages for strict format preservation.
- Review obsolete `#~` history to understand terminology changes and avoid reintroducing deprecated wording.

