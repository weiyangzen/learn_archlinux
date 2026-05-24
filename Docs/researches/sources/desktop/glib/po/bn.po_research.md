# Research: sources/desktop/glib/po/bn.po

Source group: `group-009920-2de9e07cb6c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/glib/po/bn.po`

**Purpose**
- Bengali (`bn`) gettext catalog for GLib/GIO user-facing and diagnostic strings.
- Maps upstream `msgid` strings (mostly errors/help text) to Bengali `msgstr` used at runtime by i18n-enabled GLib consumers.

**Important symbols / configuration**
- PO header metadata: project/version lineage, translator history, encoding (`utf-8`), language/team fields.
- `Plural-Forms: nplurals=2; plural=(n != 1);` controls plural selection for Bengali at runtime.
- Contextual translations via `msgctxt` (for example `GDateTime`, month/weekday forms) prevent collisions.
- Format-sensitive entries include `#, c-format` and plural blocks (`msgid_plural`, `msgstr[0/1]`), requiring placeholder/index correctness.
- Contains workflow markers such as `#, fuzzy` and some obsolete entries (`#~`).

**Dependencies**
- Consumed by GNU gettext tooling (`msgfmt`, merge/update workflows) and GLib’s localization load path.
- Coupled to source references from many GLib/GIO modules (`gbookmarkfile.c`, `gconvert.c`, `gdbus*.c`, `gsettings-tool.c`, etc.).
- Depends on stable placeholder semantics from C format strings (`%s`, `%d`, `%lu`, positional `%1$s`).

**Integration role**
- Central Bengali locale layer for cross-module GLib runtime messaging: file I/O, streams, sockets, D-Bus, schema tools, regex, option parsing, date/time labels.
- Affects CLI UX and application error surfaces indirectly wherever GLib/GIO propagates localized errors.

**Risks**
- Staleness risk: header dates indicate old revision relative to template creation; many newer strings appear untranslated (`msgstr ""`) or fuzzy.
- Quality risk from fuzzy carryovers and inconsistent terminology across subsystems.
- Functional risk if format specifiers or plural entries are edited incorrectly (can break runtime formatting or produce wrong plural output).
- Coverage gaps likely in newer D-Bus/GSettings-related strings where Bengali translation is missing.

**Study notes**
- Prioritize audit of `fuzzy` and empty `msgstr` entries, especially high-frequency errors and CLI help.
- Validate placeholder parity (`msgid` vs `msgstr`) and plural completeness with gettext validation tools.
- Keep `msgctxt`-separated date/time vocabulary consistent (full/abbrev month/day sets currently partially missing).

