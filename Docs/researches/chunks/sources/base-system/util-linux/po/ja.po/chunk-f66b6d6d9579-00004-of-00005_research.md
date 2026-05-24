## CHUNK Notes — `sources/base-system/util-linux/po/ja.po` (bytes `786432-1048576`)

### Purpose
This chunk is part of the Japanese gettext catalog for util-linux. It maps English CLI/help/error strings (`msgid`) to Japanese (`msgstr`) for many tools, especially `sys-utils/*`, `term-utils/*`, and `text-utils/*`.

### Important symbols/configuration
- `#: path:line` links each translatable string to source locations (e.g., `sys-utils/unshare.c`, `term-utils/script.c`, `text-utils/column.c`).
- `#, c-format` marks format-checked strings with `%` placeholders.
- `#, fuzzy` marks uncertain/outdated translations needing review.
- Empty `msgstr ""` entries exist (untranslated strings).
- Plural handling appears via `msgid_plural` + `msgstr[0]`.
- Obsolete historical entries appear under `#~ ...`.

### Dependency and integration role
- Depends on GNU gettext tooling and locale loading (`ja` locale at runtime).
- Integrates with many binaries: `setpriv`, `setsid`, `swapoff/swapon`, `umount`, `unshare`, `wdctl`, `zramctl`, `agetty`, `mesg`, `script*`, `setterm`, `wall/write`, `bits/column/hexdump/more/pg/rev/ul`, etc.
- Functional behavior is unchanged; this file affects user-visible Japanese UX, help text, and diagnostics.

### Risks
- `fuzzy` and empty translations can cause mixed-language output and operator confusion.
- Format-string mismatches in `c-format` messages are high risk (runtime formatting errors/warnings).
- Rapidly evolving options (seen here for Landlock, `unshare`, `swapon --annotate`, `column --table-*`) can leave Japanese help stale or inaccurate.
- Chunk starts mid-content (boundary artifact), so full-context validation must be done on full file.

### Study notes
- Prioritize audit of:
  1. `fuzzy` entries in security/sandboxing paths (`setpriv-landlock`, `unshare`).
  2. Empty `msgstr` entries for new options/help lines.
  3. `c-format` placeholder parity between `msgid` and `msgstr`.
- Useful checks: `msgfmt --check --check-format`, plus grep for `#, fuzzy` and `msgstr ""` in this PO file.
