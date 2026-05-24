# Research: sources/desktop/gtk/po/eo.po

Source group: `group-010649-7676912a889e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/po/eo.po`

**Purpose**
- Esperanto (`eo`) gettext catalog for GTK/GDK/GSK strings: runtime errors, widget labels, dialogs, accessibility roles/actions, print stack UI, and GTK tooling CLI/help text.

**Important symbols/configuration**
- PO header metadata defines catalog behavior and provenance:
  - `Project-Id-Version: gtk+`
  - `Language: eo`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `POT-Creation-Date` / `PO-Revision-Date` (template vs translation freshness).
- Core gettext units present:
  - `msgid` / `msgstr`
  - `msgid_plural` + `msgstr[0]` / `msgstr[1]`
  - `msgctxt` for disambiguation (`keyboard label`, `accessibility`, `printer option`, etc.).
- Source references (`#: path:line`) tie each string to C/UI files for traceability.
- Obsolete/deprecated entries are retained as `#~ ...` at the end.

**Dependencies**
- GNU gettext PO tooling (`msgfmt`, merge/update workflows).
- GTK i18n extraction/merge pipeline from C and `.ui` sources.
- Runtime locale loading in GTK via translation domain/catalog lookup.

**Integration role**
- Supplies end-user Esperanto text across major GTK subsystems:
  - Platform backends (X11/Wayland/Win32/macOS/Android), rendering (GL/EGL/Vulkan), clipboard/DnD.
  - File chooser, places/network UI, printing dialogs/backends (CUPS/CPDB/file), inspector/dev tools.
  - Accessibility naming and action text used by assistive tech paths.

**Risks**
- Format-string integrity risk (`%s`, `%d`, `%u`, `%p`, positional forms like `%2$d`) if translations diverge.
- Mnemonic/shortcut semantics risk from `_` markers and key-label contexts.
- Strict token strings (calendar/unit/protocol guidance) can break behavior if altered beyond allowed values.
- Evidence of possible quality drift: mixed untranslated/awkward entries and historical `#, fuzzy` obsolete items.
- Large catalog breadth increases chance of inconsistent terminology across subsystems.

**Study notes**
- Validate with `msgfmt --check --check-format` to catch placeholder/plural issues.
- Prioritize review of high-impact/error-path strings and `msgctxt`-sensitive UI labels.
- Compare against current POT to identify stale/obsolete coverage and untranslated regressions.

