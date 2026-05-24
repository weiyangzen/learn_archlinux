# Research: sources/desktop/gtk/po/gl.po

Source group: `group-010657-935d70453e33`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/po/gl.po`

**Purpose**
- Galician (`gl`) gettext catalog for GTK/GDK/GSK user-visible strings: runtime errors, dialogs, accessibility labels, inspector/tooling UI, printing, file chooser, media controls, etc.
- Provides localized text for both core library UX and GTK command-line tools.

**Important symbols/configuration**
- PO header metadata defines translation behavior and provenance:
  - `Language: gl`, `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `POT-Creation-Date: 2026-03-15`, `PO-Revision-Date: 2026-03-18`
  - GNOME-specific metadata (`X-DL-*`, `X-Project-Style: gnome`)
- Uses key gettext constructs extensively:
  - `msgctxt` for disambiguation (e.g., `keyboard label`, `accessibility`, `printer option`)
  - `msgid_plural`/`msgstr[0..]` for pluralized messages
  - `c-format` entries with printf placeholders requiring strict placeholder parity
- Contains active entries plus obsolete/fuzzy historical entries at bottom (`#~`, `#, fuzzy`).

**Dependencies**
- Gettext toolchain (`msgfmt`, `msgmerge`, PO editors like Poedit).
- GTK source message extraction (`xgettext`/GNOME l10n pipeline) from referenced C/UI files.
- Runtime locale loading via GLib/GTK i18n mechanisms.

**Integration role**
- Part of GTK’s localization package; compiled into `.mo` and loaded when locale is Galician.
- Affects end-user UI text across many GTK subsystems and backends (X11/Wayland/Win32/macOS, print stack, inspector, tools).

**Risks**
- Format-string safety: any mismatch in `%s/%d/%p/%u` or plural placeholders can cause runtime issues.
- Quality drift: visible inconsistencies/typos and occasional untranslated strings suggest QA gaps (e.g., some English remnants, terminology inconsistency).
- Context sensitivity: short labels (keyboard/accelerators) must remain compact and semantically correct; wrong translations can harm usability/accessibility.
- Obsolete/fuzzy blocks can hide stale terminology if accidentally revived without review.

**Study notes**
- Run strict validation: `msgfmt --check --check-format`.
- Prioritize QA on high-impact domains: error messages, file chooser, print dialogs, accessibility role/action strings.
- Audit inconsistencies against upstream `msgid` and other GNOME Galician catalogs for terminology normalization.
- Review fuzzy/obsolete entries before future merges to avoid regressing newer translations.

