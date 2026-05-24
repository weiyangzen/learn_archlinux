# Research: sources/desktop/kwin/po/sr@ijekavianlatin/kwin.po

Source group: `group-011172-c79913ffb6c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/sr@ijekavianlatin/kwin.po`

**Purpose**
- Serbian (Ijekavian Latin) localization catalog for KWin UI/CLI/runtime strings.
- Maps `msgid` (source English) to `msgstr` translations used across core compositor, debug tools, plugins, dialogs, and config UIs.

**Important symbols / configuration**
- GNU gettext PO metadata is present and significant:
  - `Language: sr@ijekavianlatin`
  - `Plural-Forms: nplurals=4; ...` (critical for correct Serbian plural handling)
  - `X-Accelerator-Marker: &`, `X-Text-Markup: kde4`, `X-Environment: kde`
- Catalog freshness mismatch:
  - `POT-Creation-Date: 2026-05-22`
  - `PO-Revision-Date: 2017-12-03`
- Many entries are untranslated (`msgstr ""`) and/or marked `#, fuzzy`.
- Contains active entries plus obsolete history entries (`#~ ...`) at the end.

**Dependencies**
- Depends on KDE i18n/gettext toolchain (`xgettext/msgmerge/msgfmt`) and KWin KI18n runtime loading.
- Source references (`#: file:line`) tie directly to KWin C++/QML/UI files (e.g., Wayland/X11 backends, `debug_console`, effects plugins, rules KCFG metadata).

**Integration role**
- Provides locale-specific UI text for:
  - Runtime notifications/errors (ICC profile, PipeWire, output management, Xwayland crash).
  - Input/debug instrumentation labels (mouse/tablet/gesture/hardware switch events).
  - Effect/plugin configuration UIs and action labels.
  - Window management actions, shortcuts, desktop/screen switching, rules metadata.
- Acts as a cross-cutting localization surface for both user-facing and diagnostic flows.

**Risks**
- Stale translation state likely causes mixed-language UX (English fallback + Serbian).
- `fuzzy` entries may be semantically outdated, especially for newer Wayland/features.
- Large high-churn areas (debug console, effects, rulesettings) increase regression risk during string updates.
- Inconsistent terminology risk across old/new strings (e.g., “window menu”, “fullscreen”, “tile”, “grid/overview”).

**Study notes**
- Prioritize review of untranslated/fuzzy clusters in:
  - `debug_console.*` (new tablet/gesture/hardware-switch vocabulary),
  - Wayland/output management and PipeWire errors,
  - Overview/Grid/Tiles editor/QML UI strings,
  - `rulesettings.kcfg` rule labels (large policy surface).
- Validate plural behavior with `%1 second(s)` and other numeric strings against Serbian 4-form rules.
- Keep obsolete `#~` entries out of active quality metrics; focus on non-obsolete unresolved entries first.

