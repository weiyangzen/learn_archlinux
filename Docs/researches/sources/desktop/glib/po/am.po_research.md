# Research: sources/desktop/glib/po/am.po

Source group: `group-009913-d9772be4e55e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/po/am.po`

**Purpose**
- Amharic (`Language: am`) gettext catalog for GLib/GIO user-facing diagnostics, CLI help text, and date/time locale strings.
- Maps `msgid` (English source) to `msgstr` translations consumed by GLib at runtime.

**Important symbols/configuration**
- Standard PO header present, but very old metadata (`POT-Creation-Date: 2011-09-04`, `PO-Revision-Date: 2003-01-16`).
- Uses `msgctxt` for context-sensitive strings (`GDateTime`, month/weekday forms).
- Contains pluralizable entries (`msgid_plural` with `msgstr[0]`, `msgstr[1]`), but many are empty.
- Has `#, fuzzy` flags and `#~` obsolete entries, indicating partial/uncertain/stale translation state.
- Large number of empty `msgstr ""` entries.

**Dependencies**
- Depends on gettext PO toolchain and GLib i18n integration.
- Source references span many modules (`glib/*`, `gio/*`), so updates track string extraction from those components.

**Integration role**
- Provides localization layer for errors/messages across filesystem, encoding, regex, D-Bus, sockets, schema tools, etc.
- If not translated, runtime likely falls back to English msgids for those entries.

**Risks**
- Very incomplete coverage: many untranslated strings reduce UX consistency.
- Fuzzy and stale content may introduce semantic mismatch in critical error messages.
- Missing/weak plural handling coverage can produce incorrect grammar for counts.
- Old catalog age suggests drift from modern GLib string set.

**Study notes**
- Prioritize auditing empty/fuzzy entries and placeholder fidelity (`%s`, `%d`, `%lu`).
- Verify high-impact domains first: filesystem failures, D-Bus/auth, network/socket errors, CLI usage/help.
- Check date/time format choices and `msgctxt` variants for locale correctness.

---

## `sources/desktop/glib/po/an.po`

**Purpose**
- Aragonese (`Language: an`) gettext catalog for GLib/GIO, translating broad runtime and tooling messages.

**Important symbols/configuration**
- Header is newer and more complete (`POT-Creation-Date: 2013-04-27`, `Plural-Forms: nplurals=2; plural=(n != 1);`).
- High coverage across `gio`, `glib`, and tool binaries (`gdbus-tool`, `gsettings-tool`, `glib-compile-*`, `gresource-tool`).
- Extensive use of `msgctxt` for date/month variants, including “with day” contexts.
- Includes plural forms consistently in many entries.

**Dependencies**
- Same gettext/PO pipeline plus GLib string extraction flow.
- Coupled to exact msgids and format placeholders emitted by GLib/GIO source.

**Integration role**
- Acts as a near-full localization pack for Aragonese across core libraries and developer/user CLI tools.
- Supports runtime error reporting and command help in Aragonese, improving end-to-end localization quality.

**Risks**
- Catalog still tied to 2013 source snapshot, so newer upstream strings may be missing.
- Translation quality issues may exist (typos/inconsistencies), which can affect clarity.
- Any placeholder mismatch risk remains critical (`%s`, `%d`, plurals), especially in error and CLI text.

**Study notes**
- This file is a strong baseline for complete PO structure and plural/context handling.
- Good candidate as reference when filling sparse locales (like `am.po`) for formatting conventions and coverage breadth.
- For maintenance, diff against current POT to identify drift and untranslated additions quickly.

