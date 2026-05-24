# Research: sources/desktop/kwin/po/lv/kwin.po

Source group: `group-011074-a5be2a5d9814`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/lv/kwin.po`

### Purpose
Latvian (`lv`) gettext catalog for KWin (KDE window manager/compositor). It localizes user-facing strings across core KWin, Wayland/X11 backends, effects/plugins, helper tools, debug console, and window/action menus.

### Important symbols / configuration
- PO header metadata:
  - `Project-Id-Version: kwin`
  - `POT-Creation-Date: 2026-05-22`
  - `PO-Revision-Date: 2026-02-06`
  - `Language: lv`
  - `X-Generator: Lokalize 25.12.1`
- Pluralization rule is explicitly defined:
  - `Plural-Forms: nplurals=3; plural=(n%10==1 && n%100!=11 ? 0 : n != 0 ? 1 : 2);`
- Context-sensitive keys are heavily used via `msgctxt` (critical for disambiguation like button names, actions, tooltips).
- Mixed format markers:
  - `kde-format`, `kde-kuit-format` (includes rich-text/KUIT strings).
- Contains active, fuzzy, and obsolete entries:
  - `#, fuzzy` indicates translation needs review.
  - `#~` marks removed/legacy strings retained as history.

### Dependencies
- GNU gettext PO pipeline.
- KDE i18n stack (KLocalizedString extraction/lookup).
- Source references span C++, QML, and `.ui` forms, so this file depends on upstream msgid stability and extraction from those files.

### Integration role
Acts as the Latvian localization layer for runtime UI text in KWin and related modules (effects, configuration UIs, dialogs, CLI/help text). It is not executable logic but directly affects UX clarity and correctness.

### Risks
- Fuzzy/untranslated entries can ship awkward or missing Latvian text.
- Placeholder integrity risk (`%1`, `%2`, etc.) in fuzzy edits.
- Terminology inconsistency risk across old/new strings (e.g., pointer/cursor wording shifts).
- Visible probable typo/mismatch examples exist (e.g., “Extra Button 17” mapped to text ending in `14`; one “Ctr” typo in a Ctrl string).
- Some new strings still have empty `msgstr` (e.g., a few helper/prompt/output-management lines), causing fallback to English.

### Study notes
- Prioritize review of all `#, fuzzy` and empty `msgstr` entries.
- Validate catalog with strict checks (`msgfmt --check`-style validation) for placeholders and plural forms.
- Run focused terminology pass for consistency in input/device/window-management vocabulary.

