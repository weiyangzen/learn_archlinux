# Research: sources/desktop/kwin/po/hr/kwin.po

Source group: `group-011031-e15ec2bb3cc7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/hr/kwin.po`

### Purpose
Croatian (`hr`) gettext catalog for KWin UI/runtime strings. It localizes user-facing text from core compositor, input/debug tooling, plugins, window actions, and Wayland/X11 paths.

### Important symbols and configuration
- PO header fields:
  - `Project-Id-Version: kwin 0`
  - `POT-Creation-Date: 2026-05-22`
  - `PO-Revision-Date: 2011-07-12` (very old vs template date)
  - `Language: hr`
  - `Plural-Forms: nplurals=3; ...` (Croatian plural logic)
- Core gettext structures:
  - `msgid` source string, `msgstr` Croatian translation.
  - `msgctxt` disambiguation for identical source text (e.g., mouse buttons, action labels).
  - `#, fuzzy` marks uncertain/outdated translations.
  - `#~` entries are obsolete (kept for history; not active at runtime).
- Source mapping comments (`#: path:line`) link strings to KWin code locations.

### Dependencies
- KDE/Qt i18n pipeline (`kde-format`, KUIT markup, UI `.ui` + QML + C++ extracted strings).
- Runtime consumers are KWin modules referenced in comments (Wayland backend, debug console, plugins, window actions, rules KConfig schemas, etc.).
- Correct plural/format placeholders (`%1`, etc.) must match source expectations.

### Integration role
This file is the Croatian localization layer for a broad cross-section of KWin:
- Compositor/session/runtime errors.
- Debug/input event inspector labels.
- Plugin configuration UIs and effect actions.
- Window menu/actions, desktop/screen switching, rules schema labels.
- Wayland/Xwayland and output-management diagnostics.

### Risks
- Large untranslated surface: many `msgstr ""` entries imply fallback to English.
- Staleness risk: 2011 revision date with 2026 POT indicates major drift.
- `fuzzy` entries may be semantically wrong in current UI context.
- Terminology inconsistency likely across old/new strings (X11-era vs modern Wayland terminology).
- Placeholder/markup mismatch risk if edited incorrectly (`%1`, KUIT tags, accelerators `&`).

### Study notes
- Prioritize updating high-impact untranslated clusters:
  - Wayland/output management errors.
  - Debug console/input labels.
  - Window actions and plugin toggles shown frequently.
- Review and resolve all `fuzzy` entries before release.
- Validate plural forms and accelerator collisions after updates.
- Obsolete `#~` block is useful for migration context but should not guide current wording without source verification.

