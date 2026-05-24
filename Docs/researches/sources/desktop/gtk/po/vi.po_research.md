# Research: sources/desktop/gtk/po/vi.po

Source group: `group-010709-45f41072f4a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/po/vi.po`

### Purpose
Vietnamese (`vi`) gettext catalog for GTK, mapping English UI/runtime strings (`msgid`) to Vietnamese (`msgstr`) across GTK/GDK/GSK core, platform backends, print/media modules, inspector tooling, and CLI utilities.

### Important symbols/configuration
- PO header metadata:
  - `Project-Id-Version: gtk.po-ui main`
  - `POT-Creation-Date: 2024-01-12`
  - `PO-Revision-Date: 2024-01-13`
  - `Language: vi`, `charset=UTF-8`
  - `Plural-Forms: nplurals=1; plural=0;` (Vietnamese single plural form)
- Structural markers:
  - `#:` source references (`path:line`) tie each string to GTK source/UI files.
  - `#, c-format` indicates printf-style placeholders must be preserved.
  - `msgctxt` disambiguates same English text in different domains (keyboard/accessibility/printing/etc.).
  - `msgid_plural` + `msgstr[0]` handles plural-capable source strings.
  - `#~` entries are obsolete/removed historical translations.

### Dependencies
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and GTK i18n build/install flow.
- Runtime locale resolution (`LANG`/`LC_MESSAGES`) in GLib/GTK.
- Upstream source string stability: references span C sources and `.ui` XML files; changes upstream require merge/update.

### Integration role
- Acts as a shared locale layer for almost all user-facing GTK messages in Vietnamese:
  - Low-level backend errors (EGL/GLX/WGL, clipboard/DnD, image loaders).
  - Core widgets/dialogs (file chooser, color/font chooser, password/search/shortcuts).
  - Accessibility role/action labels.
  - Printing stack (CUPS/CPDB/file backend options/status/auth flows).
  - Developer tools and GTK Inspector strings.
- High blast radius: one catalog influences desktop app UX consistency across many GTK-based apps.

### Risks
- Placeholder/format risks in `c-format` entries (`%s`, `%d`, positional `%1$s/%2$d`) can cause runtime formatting errors if mismatched.
- Context-sensitive collisions: same `msgid` in different `msgctxt` can be mistranslated if context ignored.
- Accelerator mnemonic conflicts (`_` markers) can break shortcut behavior or clash in menus.
- Terminology consistency risk due to very broad domain coverage (graphics, accessibility, printing, CLI).
- Obsolete block (`#~`) is large; accidental revival or confusion during merges is possible.

### Study notes
- Prioritize QA on:
  - `c-format` and pluralized entries.
  - Keyboard/accessibility contexts (`msgctxt "keyboard label"`, `"accessibility"`).
  - Printing/backend technical strings where mistranslation impacts troubleshooting.
- For maintenance, diff against new POT updates by subsystem (GDK, GTK widgets, print, tools) rather than one monolithic pass.
- Keep an eye on strings intentionally left in English technical form (e.g., many OpenType feature names) to ensure this is deliberate, not missed translation.

