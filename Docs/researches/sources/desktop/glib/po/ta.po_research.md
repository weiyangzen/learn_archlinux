# Research: sources/desktop/glib/po/ta.po

Source group: `group-009986-84a874553fa1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/glib/po/ta.po`

### Purpose
Tamil (`ta`) gettext catalog for GLib/GIO user-facing strings (CLI help, runtime errors, date/time labels, networking/file/D-Bus diagnostics). It localizes `msgid` English source strings into Tamil `msgstr`.

### Important symbols / configuration
- PO header metadata:
  - `Project-Id-Version: glib.master.ta`
  - `POT-Creation-Date: 2014-09-15`
  - `PO-Revision-Date: 2014-09-15`
  - `Language: ta`
  - `Plural-Forms: nplurals=2; plural=(n!=1);`
- Core gettext constructs:
  - `msgid` / `msgstr`
  - plural entries: `msgid_plural` + `msgstr[0]`, `msgstr[1]`
  - contextual entries: `msgctxt` (used for month/day naming variants)
  - source references: `#: ../gio/...`, `../glib/...`
- Lifecycle markers:
  - `#~` obsolete entries kept for history
  - `#, fuzzy` indicates uncertain translation needing review

### Dependencies
- GNU gettext toolchain (`msgfmt`, `msgmerge`, `xgettext`) and GLib i18n build steps.
- String keys originate from GLib/GIO C sources referenced in comments.
- Runtime locale loading depends on proper installation/compilation to `.mo`.

### Integration role
- Feeds translated UI/error text into GLib-based binaries and tools (`gsettings`, `gdbus`, `gresource`, etc.).
- Acts as compatibility layer between source code diagnostics and Tamil-speaking users.
- Must stay synchronized with upstream POT updates to avoid missing/obsolete translations.

### Risks
- **Age/staleness**: catalog is tied to 2014 POT; likely missing newer strings.
- **Format-string safety**: many `%s`, `%d`, `%u`, `%lu`, `%1$d/%2$s` placeholders; mistranslation can break runtime formatting.
- **Partial English leakage**: some messages appear untranslated or mixed-language, reducing UX consistency.
- **Semantic drift**: technical terms (D-Bus, schema, proxy, stream states) may be inconsistently translated.
- **Plural/context errors**: incorrect plural or `msgctxt` handling can produce grammatically wrong output.

### Study notes
- Prioritize QA passes:
  - `msgfmt --check --check-format ta.po`
  - review fuzzy/obsolete blocks and placeholder parity.
- Audit high-impact domains first: command usage/help text, filesystem/network errors, D-Bus/GSettings diagnostics.
- Cross-check untranslated `msgstr` or obvious English carryovers for completeness.
- If modernizing, rebase against current GLib POT, then resolve changed/removed keys systematically.

