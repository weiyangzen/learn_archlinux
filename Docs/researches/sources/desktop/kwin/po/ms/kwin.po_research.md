# Research: sources/desktop/kwin/po/ms/kwin.po

Source group: `group-011084-48f9b67d0801`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/ms/kwin.po`

### Purpose
Malay (`ms`) gettext catalog for KWin UI/CLI/runtime strings.  
It localizes messages from core compositor code, Wayland/X11 backends, debug console, effects/plugins, window actions, and rules config labels.

### Important symbols and configuration
- Header metadata:
  - `Project-Id-Version: kwin`
  - `POT-Creation-Date: 2026-05-22`
  - `PO-Revision-Date: 2010-08-23` (very old vs template date)
  - `Language: ms`
  - `Plural-Forms: nplurals=2; plural=1;`
- i18n structure:
  - `msgid` source string, `msgstr` Malay translation.
  - `msgctxt` used heavily to disambiguate same English words in different contexts.
  - `#, kde-format` indicates KDE formatting/path.
  - `#:` source references point to `.cpp`, `.ui`, `.qml`, `.kcfg`.
  - `#, fuzzy` marks uncertain/outdated translations.
  - `#~` marks obsolete historical entries.
- Placeholder/markup-bearing strings are common: `%1`, `%2`, KUIT/XML-like tags (`<para>`, `<application>`, etc.).

### Dependencies
- GNU gettext PO workflow (`xgettext/msgmerge/msgfmt` style pipeline).
- KDE localization stack (`ki18n`, `kde-format`, KUIT handling).
- Upstream string extraction from KWin C++/Qt UI/QML/KConfig schema sources.

### Integration role
This file is the Malay localization layer consumed at runtime by KWin and related helper tools (`killer`, dialog helper, plugin config UIs).  
When `msgstr` is empty or fuzzy, UI typically falls back to source English.

### Risks
- High staleness risk: template is from 2026, but revision metadata is 2010.
- Large untranslated surface (`msgstr ""` across many newer entries), especially Wayland/effects/debug features.
- Fuzzy entries can ship wrong meaning if not reviewed.
- Placeholder/markup breakage risk if translators alter `%n` ordering or KUIT tags.
- Obsolete (`#~`) blocks increase noise for maintenance and review.

### Study notes
- Prioritize translating operational/error paths first (Wayland output management, PipeWire screencast, crash/recovery, kill dialogs).
- Then prioritize high-frequency UX strings (window menu actions, virtual desktop/screen switching, overview/windowview labels).
- Run strict validation (`msgfmt --check`) after edits to catch format/plural/tag issues.
- Audit fuzzy entries and confirm terminology consistency (desktop/screen/window/action verbs) before bulk fill-in.

