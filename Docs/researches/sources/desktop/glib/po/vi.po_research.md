# Research: sources/desktop/glib/po/vi.po

Source group: `group-009995-cf1b411389b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/glib/po/vi.po`

**Purpose**
- Vietnamese (`vi`) gettext catalog for GLib/GIO user-facing strings: CLI help, runtime errors, D-Bus/network/file I/O messages, date/time names, and tooling text (`gsettings`, `gresource`, `gdbus`, schema/resource compilers).

**Important symbols/config**
- Standard PO header metadata is present and coherent (`Language: vi`, UTF-8, translator/team fields).
- `Plural-Forms: nplurals=1; plural=0;` (Vietnamese has single plural form).
- Heavy use of `#, c-format`, `msgid_plural`/`msgstr[0]`, and `msgctxt` (notably for date/time).
- Contains `#~` obsolete entries (historical removed strings).

**Dependencies**
- GNU gettext PO/MO pipeline.
- Source extraction from GLib/GIO C files (line refs under `../gio/...`, `../glib/...`).
- Runtime locale resolution in GLib/GNOME stack.

**Integration role**
- Ships as locale data used by GLib-based apps and CLI utilities at runtime.
- Also affects diagnostics developers/users see during failures (conversion, sockets, D-Bus, schemas).

**Risks**
- Catalog is dated (2016), so terminology may lag newer GLib behavior/messages.
- Formatting placeholders must stay exact (`%s`, `%d`, `%lu`, plural entries); any mismatch can break runtime formatting.
- Some wording consistency issues likely across very large catalog (mixed style/casing).

**Study notes**
- Coverage is broad and mostly complete; unlike many locales, this file translates most operational/error paths.
- Good candidate as a reference quality baseline for other partially translated locales.

---

### FILE: `sources/desktop/glib/po/wa.po`

**Purpose**
- Walloon (`wa`) gettext catalog for GLib/GIO messages, same functional scope as `vi.po` but much less complete.

**Important symbols/config**
- Header shows old maintenance state (`PO-Revision-Date: 2004`) with newer POT sync (`2011`).
- `Plural-Forms: nplurals=2; plural=n > 1;`.
- Many entries are untranslated (`msgstr ""`) and several are `#, fuzzy`.
- Includes older wording/legacy strings mixed with newer message sets.

**Dependencies**
- Same gettext toolchain and GLib/GIO source extraction workflow.
- Runtime depends on locale availability; untranslated keys fall back to source language.

**Integration role**
- Provides partial Walloon localization; where missing, users will see English (or fallback) strings.
- Impacts UX consistency in tools/errors across the GLib ecosystem.

**Risks**
- High incompleteness: many critical diagnostics/help strings are empty.
- Fuzzy entries may be semantically wrong if merged without review.
- Potential format-string safety risk if `%` placeholders diverge during future edits.
- Staleness indicates likely low active maintenance.

**Study notes**
- This file is a backlog hotspot: prioritize empty + fuzzy entries in high-visibility paths (`goption`, `gsettings`, `gdbus`, file/network errors).
- Compare against a complete locale (like `vi.po`) to systematically close gaps.

