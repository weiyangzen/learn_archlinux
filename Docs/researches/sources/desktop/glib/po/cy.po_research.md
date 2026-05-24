# Research: sources/desktop/glib/po/cy.po

Source group: `group-009926-c485e12945c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/po/cy.po`

**Purpose**
- Welsh (`cy`) gettext catalog for GLib/GIO user-facing and diagnostic strings.
- Localizes runtime errors, CLI help text, date/time names/formats, filesystem/network/DBus/socket errors, and utility tool messages.

**Important symbols / configuration**
- PO header metadata:
  - `Project-Id-Version: glib`
  - `POT-Creation-Date: 2011-09-04`
  - `PO-Revision-Date: 2009-12-21`
  - `Language: cy`
  - `Plural-Forms: nplurals=2; plural=(n==2) ? 1 : 0;`
  - `X-Generator: Virtaal 0.5.0`
- Uses standard gettext constructs:
  - `msgid`/`msgstr`
  - `msgid_plural` + indexed `msgstr[n]`
  - `msgctxt` for disambiguation (for example `GDateTime`, month/weekday contexts)
  - `#, c-format` markers for printf-style placeholders
  - `#, fuzzy` markers indicating uncertain/outdated translations
  - `#~` obsolete/deprecated historical entries.

**Dependencies**
- GNU gettext toolchain and GLib i18n loading at runtime.
- Tight coupling to source string keys from GLib/GIO C modules (via `#:` references such as `gbookmarkfile.c`, `gconvert.c`, `gdbus*.c`, `gsettings-tool.c`, `gsocket*.c`).

**Integration role**
- Participates in GLib localization build/install flow (`.po` -> compiled message catalog).
- Provides Welsh UI/CLI/error text across many subsystems, including low-level components (I/O, regex, key files, DBus, sockets), so coverage directly affects end-user and operator diagnostics.

**Risks**
- Translation staleness: catalog revision predates many referenced strings; many entries are `fuzzy` or empty `msgstr`, so fallback-to-English behavior is likely.
- Format-string safety risk in localized `c-format` messages if placeholders diverge from `msgid`.
- Terminology consistency risk across broad subsystem scope (filesystem/network/DBus/security messages).
- Incomplete calendar localization: some month abbreviations/full names are untranslated in this snapshot.

**Study notes**
- Audit priorities should be:
  - `fuzzy` entries and empty `msgstr`.
  - `msgid_plural` correctness under Welsh plural rule.
  - All `c-format` entries for placeholder parity/order.
  - High-impact operational domains first: DBus, socket/network, file/stream errors.
- Obsolete `#~` strings are useful for translation history but should not be treated as active coverage.


