## `sources/base-system/util-linux/po/cs.po` (chunk `1048576-1153151`, partial)

### Purpose
This chunk is a Czech localization segment for `util-linux`, dominated by **obsolete gettext entries** (`#~ msgid` / `#~ msgstr`). It preserves historical translations of CLI help, errors, and usage text for many utilities (`mount`, `umount`, `login`, `fdisk`, `hwclock`, `ionice`, etc.).

### Important symbols/configuration
- `#~` prefix: marks obsolete PO entries (kept for history/merge context).
- `msgid` / `msgstr`: source English text and Czech translation.
- Positional/format placeholders appear heavily: `%s`, `%d`, `%lu`, `%1$s`, etc.
- Translator notes/comments exist (e.g., uncertainty around terms like `holder`), indicating terminology risk areas.
- Many strings are multi-line option/help blocks; whitespace/alignment is semantically important for terminal output.

### Dependencies
- GNU gettext PO tooling (`msgfmt`, `msgmerge`, PO parsers).
- Upstream util-linux command sources that emit these strings.
- Locale packaging/install pipeline that compiles PO into MO catalogs.

### Integration role
- Primarily localization data, not executable logic.
- In this specific chunk, entries are largely obsolete, so they are mainly useful for translation memory and future merges rather than active runtime output.

### Risks
- Placeholder mismatch risk (`%` specifiers/order) can break runtime formatting if reactivated.
- Historical/obsolete text can drift from current CLI behavior/options.
- Inconsistent terminology and translator uncertainty may reduce UX quality.
- Wrapping/alignment issues in long help blocks can hurt readability in terminal output.

### Study notes
- If auditing active Czech UX, prioritize **non-`#~`** entries in the file.
- For any revived strings, validate:
  1. placeholder parity/order,
  2. option-name fidelity,
  3. line wrapping/indentation in rendered help output.
- This tail chunk is useful as legacy reference across many util-linux subcommands, not as authoritative current text.
