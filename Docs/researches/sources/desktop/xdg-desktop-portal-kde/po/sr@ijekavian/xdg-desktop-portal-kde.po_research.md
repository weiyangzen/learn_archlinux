# Research: sources/desktop/xdg-desktop-portal-kde/po/sr@ijekavian/xdg-desktop-portal-kde.po

Source group: `group-017724-e10666f5977f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/xdg-desktop-portal-kde/po/sr@ijekavian/xdg-desktop-portal-kde.po`

**Purpose**
- Serbian Ijekavian (`sr@ijekavian`) localization catalog for `xdg-desktop-portal-kde` UI strings.
- Maps English `msgid` text used in portal permission dialogs and sharing flows to localized `msgstr`.

**Important symbols / configuration**
- Header metadata:
  - `Project-Id-Version: xdg-desktop-portal-kde`
  - `POT-Creation-Date: 2026-05-14`
  - `PO-Revision-Date: 2017-06-04` (very old relative to template date)
  - `Language: sr@ijekavian`
  - `Plural-Forms: nplurals=4; ...` (Serbian plural logic; critical for pluralized entries).
- Formatting/context markers used throughout:
  - `#, kde-format` and `#, kde-kuit-format`
  - `msgctxt` for disambiguation (`@title:window`, `@action:button`, etc.).
- Source references (`#: src/...`) link each message to C++/QML call sites.

**Dependencies**
- KDE i18n tooling (PO/POT workflow) and runtime localization loading in KDE/Qt stack.
- String extraction/update pipeline from `src/*.cpp`, `src/*.qml` into POT, then merged into PO.
- Correct handling of KUIT markup (`<filename>`, `<application>`, `<shortcut>`, markdown list hints).

**Integration role**
- Provides user-facing translations for security/privacy-sensitive prompts:
  - screen sharing, remote desktop/control, input capture, USB access, wallpaper changes, user info sharing, screenshot flow, global shortcuts, app chooser.
- Empty `msgstr` entries fall back to source language at runtime; translated entries localize approved text.

**Risks**
- High incompleteness: many `msgstr ""` entries are untranslated.
- Multiple `#, fuzzy` entries indicate uncertain/needs-review translations.
- Staleness risk: PO last revised in 2017 while POT is from 2026, so new/changed strings likely unreviewed.
- Security UX clarity risk: untranslated or fuzzy wording in consent dialogs may reduce user comprehension.

**Study notes**
- Prioritize audit of:
  - all `fuzzy` entries,
  - pluralized blocks (`msgid_plural` with 4 forms),
  - permission/privilege prompts and warning text.
- Validate markup-preserving translations for KUIT/Markdown-constrained strings (especially lines explicitly saying `'-' is Markdown, do not translate`).
- Compare against sibling Serbian locale files (if present) to accelerate consistency fixes.

