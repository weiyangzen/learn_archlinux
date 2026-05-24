# Research: sources/desktop/glib/po/hi.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/glib/po/hi.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/glib/po/hi.po/chunk-fd538d37b608-00001-of-00002_research.md` |
| 2 | 262144-272215 | `Docs/researches/chunks/sources/desktop/glib/po/hi.po/chunk-fd538d37b608-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-fd538d37b608-00001-of-00002`

## `sources/desktop/glib/po/hi.po` (chunk `chunk-fd538d37b608-00001-of-00002`)

### Purpose
Hindi localization catalog for GLib/GIO/GIRepository user-facing strings (errors, CLI help, diagnostics, date/time names). It maps English `msgid` to Hindi `msgstr`.

### Important symbols/configuration
- PO header metadata:
  - `Project-Id-Version: glib.master`
  - `POT-Creation-Date: 2024-08-15`
  - `PO-Revision-Date: 2024-06-16`
  - `Language: hi`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Core PO constructs present:
  - `msgid` / `msgstr`
  - `msgid_plural` with `msgstr[0]`, `msgstr[1]`
  - `msgctxt` (notably for `GDateTime` and month/weekday name contexts)
  - `#, c-format` flags and positional placeholders (`%1$s`, `%2$s`, etc.)
- Source references (`#:`) tie strings to many components: `gio/*`, `glib/*`, `girepository/*`, tools like `gdbus`, `gio`, `gsettings`, `glib-compile-schemas`.

### Dependencies
- GNU gettext PO workflow (extraction/merge/compile).
- GLib/GIO runtime i18n loading for locale `hi`.
- Tight coupling to upstream source strings and format specifiers from C code.

### Integration role
- Acts as the Hindi message layer for runtime errors and command help across GLib stack.
- Influences UX quality directly for Hindi users in CLI tools and system components.
- Date/time localization entries in this file affect locale-specific formatting and calendar labels.

### Risks
- Format-string safety risk: any mismatch in `%` placeholders, positional indices, or plural forms can cause runtime formatting issues.
- Terminology consistency risk across large surface area (`bus`, `schema`, `mount`, `proxy`, etc.).
- This is only chunk 1/2 and ends mid-entry (`#, c-form...`), so validation needs full-file review before concluding completeness.

### Study notes
- Prioritize auditing all `#, c-format` entries and pluralized entries first.
- Compare technical term consistency across repeated command/help blocks (`gio`, `gdbus`, `gsettings`).
- Check context-sensitive date/time strings (`msgctxt`) separately from generic error text, since they have locale-format correctness implications.

### Chunk 2: `chunk-fd538d37b608-00002-of-00002`

## CHUNK Notes — `sources/desktop/glib/po/hi.po` (bytes `262144-272215`)

### Purpose
This chunk is Hindi (`hi`) localization data for GLib runtime/user-facing messages, mainly:
- process/spawn and environment errors,
- numeric/URI/UTF parsing errors,
- human-readable size/unit formatting strings (bytes/bits, SI/IEC prefixes, plural forms).

### Important symbols/configuration in this chunk
- `msgid` / `msgstr`: source English string to Hindi translation mapping.
- `#, c-format`: format placeholders must stay compatible (`%s`, `%d`, `%u`, `%.1f`, `%.*s`).
- `msgctxt "format-size"`: context-specific formatting templates for size rendering.
- `msgid_plural` + `msgstr[0]`, `msgstr[1]`: pluralized forms for byte/bit strings.
- Translator comments highlight strict formatting constraints:
  - keep placeholder order/change only via positional specifiers,
  - preserve no-break space in `"%.1f %s"`,
  - deprecated `g_format_size_for_display()` compatibility strings (`"%.1f KB"` etc.).

### Dependencies
- Bound to GLib call sites referenced in comments (`glib/gspawn-win32.c`, `gstrfuncs.c`, `guri.c`, `gutf8.c`, `gutils.c`).
- Consumed by gettext/libintl localization pipeline at runtime.
- Indirect dependency on locale plural rules and PO metadata (not visible in this chunk).

### Integration role
- Provides localized diagnostics and formatted units without changing program logic.
- Ensures consistent terminology across subsystems (URI, UTF conversion, spawn, size display).
- Supports both modern size APIs and deprecated compatibility output paths.

### Risks
- Placeholder mismatch can cause runtime formatting errors or crashes.
- Losing special whitespace (NBSP) in `"%.1f %s"` can violate typographic/translator intent.
- Plural index mapping must match Hindi plural rules defined in PO header.
- Some unit labels are intentionally untranslated (`kB`, `MiB`, `byte`/`bit` forms here largely English); changing them may break consistency with GLib conventions or translator guidance.

### Study notes
- Validate this file with `msgfmt --check-format` to catch format-string issues early.
- Review plural/header section in earlier file chunk to confirm `msgstr[n]` alignment.
- When editing, preserve comments and `c-format` markers; these are behavioral constraints, not documentation only.
