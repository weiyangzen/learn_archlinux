# Research: sources/desktop/kwin/po/mai/kwin.po

Source group: `group-011076-aac1eddc6cd0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/mai/kwin.po`

**Purpose**
- Maithili (`mai`) gettext catalog for KWin UI/UX strings, including core window manager text, Wayland/X11 backend messages, effects/plugins, debug console labels, and helper dialogs.
- Maps `msgid` (source English) to `msgstr` (localized Maithili), with context-sensitive entries via `msgctxt`.

**Important symbols / configuration**
- Header metadata shows project/versioning and localization rules:
  - `Project-Id-Version: kwin`
  - `POT-Creation-Date: 2026-05-22`
  - `PO-Revision-Date: 2010-09-24` (very old compared to template date)
  - `Language: mai`
  - `Plural-Forms: nplurals=2; plural=(n!=1);`
- Uses standard PO markers:
  - `#, kde-format` for KDE formatting/i18n handling.
  - `#, fuzzy` for uncertain/needs-review translations.
  - `#~` obsolete/deprecated historical strings retained for reference.
- Source references (`file:line`) tie each string to C++/QML/UI files, useful for traceability and translator context.

**Dependencies**
- KDE localization pipeline (KI18n/gettext tooling).
- KWin source extraction from C++, `.ui`, and QML files.
- Runtime locale loading in KDE session to display translated strings.

**Integration role**
- User-facing localization layer for KWin features:
  - Window actions/menus, desktop switching, rules UI labels.
  - Error and warning dialogs (ICC profiles, PipeWire/screencast, output config failures).
  - Security/permission prompts (remote control/input capture, app kill dialog).
- Supports both normal desktop UX and advanced tooling (debug console, plugin settings).

**Risks**
- High staleness risk: many `msgstr ""` untranslated entries, plus old revision date vs current POT.
- `fuzzy` translations can cause semantic drift in critical actions (terminate, fullscreen, input control).
- Placeholder/format risk (`%1`, `%2`, shortcut hints) if mistranslated or reordered incorrectly.
- Technical term consistency risk (`Wayland`, `Xwayland`, `AdaptiveSync`, `V120`) across entries.

**Study notes**
- Prioritize untranslated/fuzzy strings in safety-critical paths: kill dialog, permission prompts, output management errors.
- Validate catalog with `msgfmt --check` and placeholder consistency checks.
- Review `msgctxt`-scoped duplicates carefully (same English word, different UI meaning).
- Use newer upstream locale catalogs as reference to reduce legacy wording drift and improve term consistency.

