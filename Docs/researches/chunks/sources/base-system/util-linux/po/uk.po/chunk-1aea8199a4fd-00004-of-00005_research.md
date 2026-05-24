## `sources/base-system/util-linux/po/uk.po` (chunk `chunk-1aea8199a4fd-00004-of-00005`)

### Purpose
This chunk is a Ukrainian gettext catalog segment for `util-linux`, covering user-facing strings from many tools (`mount/umount`, namespace tools, privilege tools, swap/zram/watchdog tools, terminal tools, text filters/pagers). It localizes CLI help, diagnostics, warnings, and status output.

### Important symbols/configuration
- `msgid` / `msgstr`: English source string to Ukrainian translation mapping.
- `msgid_plural` + `msgstr[0..3]`: Ukrainian plural handling (4-form plural usage appears consistently in this chunk).
- `#, c-format`: format-string-sensitive entries (`%s`, `%d`, `%ju`, `PRI*` macros) that must preserve placeholders.
- `#, fuzzy`: at least one uncertain translation marker (`prlimit.c` usage line).
- `#:` source references: ties each string to specific C files/lines (important for maintenance and review).
- `#~`: obsolete/removed historical translations retained for translator context.

### Dependencies
- GNU gettext workflow (`xgettext/msgmerge/msgfmt`) and runtime NLS loading in util-linux.
- Tight coupling to source option syntax and command tokens from:
  - `sys-utils/*` (mount/nsenter/unshare/setpriv/swapon/zramctl/etc.)
  - `term-utils/*` (agetty/script/more/write/wall/setterm/etc.)
  - `text-utils/*` (column/hexdump/pg/more/etc.)

### Integration role
This file is part of the i18n layer. It does not change behavior directly, but it shapes operator UX, troubleshooting clarity, and safe command usage in Ukrainian locales. Build/runtime integration depends on compiled message catalogs matching current source strings.

### Risks observed in this chunk
- One clearly untranslated/empty item: `umount.c` `-g, --graceful` has empty `msgstr`.
- Potential command-token drift in help text (some command names appear translated even where translators are warned not to translate command words), which can mislead copy-paste usage.
- Placeholder integrity risk in many `c-format` strings; any mismatch can break runtime formatting.
- `fuzzy` entries may indicate stale or not fully reviewed translations.
- Mixed old `#~` entries suggest churn; stale guidance can confuse maintainers.

### Study notes
- Prioritize QA on: placeholder parity, untranslated entries, and command-token preservation.
- Cross-check high-impact tools first: `mount/umount`, `nsenter/unshare`, `setpriv`, `swapon/swapoff`, `script/more/column`.
- For this chunk specifically, verify `umount --graceful` translation completeness and any “do not translate command name” violations.
