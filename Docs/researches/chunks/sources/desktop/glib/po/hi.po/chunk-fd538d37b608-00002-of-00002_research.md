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
