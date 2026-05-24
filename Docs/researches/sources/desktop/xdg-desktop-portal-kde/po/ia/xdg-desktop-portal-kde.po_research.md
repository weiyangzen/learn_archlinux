# Research: sources/desktop/xdg-desktop-portal-kde/po/ia/xdg-desktop-portal-kde.po

Source group: `group-017701-cf605d6f7abd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/xdg-desktop-portal-kde/po/ia/xdg-desktop-portal-kde.po`

**Purpose**
- Interlingua (`ia`) localization catalog for `xdg-desktop-portal-kde`.
- Translates user-facing permission/dialog text across portal features: app chooser, file picker, global shortcuts, input capture, screencast/remote desktop, screenshot, USB access, wallpaper, and user info sharing.

**Important symbols/configuration**
- Standard PO header fields are present and current (notably `POT-Creation-Date: 2026-05-14`, `PO-Revision-Date: 2026-05-14`, `Language: ia`, `Plural-Forms: nplurals=2; plural=n != 1;`).
- Uses `msgctxt` heavily for disambiguation (UI roles like `@title:window`, `@action:button`, tooltip/info contexts).
- Includes pluralized entries with `msgid_plural` + `msgstr[0/1]`.
- Uses KDE formatting markers: `#, kde-format` and `#, kde-kuit-format`.
- Contains markup-sensitive strings (`<filename>`, `<application>`, `<command>`, `<interface>`, `<shortcut>`, `<nl/>`) and positional placeholders (`%1`, `%2`).
- Has many obsolete historical entries (`#~`) and a few fuzzy-marked old entries.

**Dependencies**
- Gettext PO workflow (`msgid/msgstr`, plural rules, context keys).
- KDE i18n stack (KLocalizedString/KUIT parsing and QML/C++ extraction references like `src/*.cpp`, `src/*.qml`).
- Translator tooling metadata indicates Lokalize (`X-Generator: Lokalize 25.04.0`).

**Integration role**
- This file is the language resource loaded when desktop locale is Interlingua.
- Source references tie each translation directly to portal UI prompts that gate security-sensitive actions (screen share, remote control, USB, background running), so clarity here affects user consent decisions.

**Risks**
- Placeholder/markup mismatch risk (`%1/%2`, XML-like tags, Markdown list dashes in some strings) could break rendering or meaning.
- Terminology and punctuation consistency issues are visible in places (spacing, capitalization, occasional awkward phrasing), which can reduce trust in permission dialogs.
- Obsolete/fuzzy legacy entries increase maintenance noise and can hide regressions during updates.
- Security-adjacent dialogs depend on precise wording; ambiguous translations can cause mis-consent.

**Study notes**
- Validate with strict PO checks (`msgfmt --check --check-format`) focusing on placeholders and KUIT tags.
- Diff against current POT for untranslated/fuzzy drift around newer features (input capture, virtual outputs, restore-on-future-sessions).
- Review security/privilege prompts first for linguistic precision and consistency before lower-risk UI labels.

