### CHUNK Notes: [sources/desktop/glib/po/ka.po](/home/sansha/Github/learn_archlinux/sources/desktop/glib/po/ka.po)

**Purpose**
- Georgian (`ka`) gettext catalog entries for GLib runtime/user-facing messages.
- This chunk is heavily focused on error diagnostics and size/units formatting strings.

**Important Symbols / Configuration in this Chunk**
- `msgid` / `msgstr` mappings for GLib subsystems: `gregex`, `gshell`, `gspawn-*`, `gstrfuncs`, `guri`, `gutf8`, `gutils`.
- Format-sensitive flags:
  - `#, c-format` and `#, no-c-format` markers indicate placeholder-sensitive translations.
  - `msgid_plural` + `msgstr[0]`, `msgstr[1]` pluralized entries are present.
  - `msgctxt "format-size"` context-specific numeric/unit formatting.
- Translator comments include strict constraints (for example preserving no-break space in `"%.1f %s"` and legacy compatibility note for deprecated `KB` behavior).

**Dependencies**
- Upstream source strings originate from GLib C sources (references like `glib/gregex.c:...`).
- Depends on gettext toolchain semantics (`msgfmt`, runtime locale lookup) for correctness.
- Indirectly tied to PCRE/URI/UTF handling code paths via translated diagnostics.

**Integration Role**
- Provides localized text for GLib APIs consumed by desktop apps; affects CLI/log/error output and size formatting in Georgian locale.
- Acts as a cross-module i18n layer: regex parsing errors, process spawning failures, URI parsing, UTF conversion, and storage/bit-size display.

**Risks / Quality Concerns**
- Placeholder/escaping correctness is critical (`%s`, `%ld`, `%lu`, `%.*s`, backslash escapes like `\\`): mismatch can break runtime formatting.
- Some entries appear untranslated or partially localized (for example English `msgstr` for some regex messages, `EiB` unit left as Latin), which may be intentional but creates mixed-language UX.
- High-fragility strings with punctuation/quotes and symbolic tokens (`\\g`, `(?P`, `(*MARK)`, `“<”`) can be easily corrupted by editing.
- Chunk starts mid-entry, so full-file validation (headers/plural rules) is not visible here.

**Study Notes**
- For validation, prioritize checks on:
  - all `c-format` entries for placeholder parity,
  - plural form behavior for Georgian in file header (not visible in this chunk),
  - consistency of technical tokens (`\\`, regex verbs, URI/IP examples).
- Good mapping index from this chunk:
  - regex errors: `glib/gregex.c`,
  - shell quoting/spawn errors: `glib/gshell.c`, `glib/gspawn-*.c`,
  - numeric/URI/UTF parsing: `glib/gstrfuncs.c`, `glib/guri.c`, `glib/gutf8.c`,
  - size/unit presentation: `glib/gutils.c`.
