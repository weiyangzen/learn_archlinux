# Research: sources/desktop/gtk/po/meson.build

Source group: `group-010676-8f672db53b8f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/po/mai.po`

**Purpose**
- GNU gettext PO catalog for Maithili (`Language: mai`) translations of GTK/GDK/UI strings, including dialogs, file chooser, printing, keyboard labels, and backend/runtime errors.

**Important symbols/configuration**
- Standard PO header metadata (`Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, `Last-Translator`, `Content-Type`, etc.).
- Plural rule: `Plural-Forms: nplurals=2; plural=(n!=1);`.
- Uses contextual translations via `msgctxt` (e.g., `"keyboard label"`, `"Stock label"`), and plural entries via `msgid_plural`.
- Quality/state markers are present:
  - `#, fuzzy` entries (needs review).
  - Obsolete entries prefixed with `#~` (historical, ignored in active catalog).

**Dependencies**
- Gettext toolchain (`msgid/msgstr`, plural handling, context handling).
- GTK/GDK source references (`#: file:line`) indicate strings are extracted from many modules (`gdk/*`, `gtk/*`, `modules/printbackends/*`, tests).

**Integration role**
- Provides locale-specific UI text at runtime when Maithili locale is active.
- Bridges many subsystems (core widgets, file/print dialogs, backend auth/status flows) through one translation catalog.

**Risks**
- Multiple `fuzzy` and some empty/untranslated `msgstr` values can cause mixed-language UI.
- Format-sensitive strings (`%s`, `%d`, `%H:%M`, etc.) require exact placeholder compatibility; translator mistakes can break runtime formatting.
- Catalog appears historically old (header dates around 2009/2010), increasing risk of drift versus current source strings.
- A few visible semantic inconsistencies suggest potential mistranslations in edge prompts.

**Study notes**
- Prioritize review of `fuzzy`, empty, and pluralized entries first.
- Validate all `c-format`/time-format strings for placeholder parity.
- Audit high-impact UX paths first: file chooser, print/auth dialogs, and error reporting.

---

## `sources/desktop/gtk/po/meson.build`

**Purpose**
- Meson i18n build configuration for extracting translatable strings and registering GTK gettext domain.

**Important symbols/configuration**
- `i18n = import('i18n')`.
- `xgettext_args` defines extraction behavior:
  - bug-report URL
  - comment extraction
  - UTF-8 source decoding
  - many `--flag=...:...:c-format` annotations for GLib/GTK printf-style APIs.
- `i18n.gettext('gtk40', args: xgettext_args)` declares gettext domain and extraction args.

**Dependencies**
- Meson `i18n` module.
- GNU gettext/xgettext.
- GLib/GTK API naming conventions (the flagged functions must match real call sites).

**Integration role**
- Build-time i18n control point: ensures msgids are extracted correctly and format-checked for the `gtk40` domain.
- Directly affects PO/POT generation quality and translator safety.

**Risks**
- If function flag positions are wrong/outdated, format checks may be missed or false-positive.
- As APIs evolve, unlisted formatting functions may stop being properly validated.
- Domain consistency is critical: runtime textdomain must match `gtk40`, or translations won’t resolve.

**Study notes**
- Keep `xgettext_args` synchronized with current GLib/GTK formatting APIs.
- When adding new translatable wrapper functions, add corresponding `--flag` entries.
- Verify catalog/domain alignment with existing PO headers during modernization work.

