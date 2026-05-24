## CHUNK `chunk-e73f93c52d53-00004-of-00004` — `sources/base-system/util-linux/po/de.po`

### Purpose
This chunk is the tail of the German gettext catalog for util-linux. It localizes CLI help text, runtime errors, prompts, and status lines for multiple `term-utils` and `text-utils` programs.

### Important symbols and configuration
- `msgid` / `msgstr`: English source string to German translation mapping.
- Source anchors like `#: term-utils/agetty.c:2492`: link each message to exact C call sites.
- Flags like `#, c-format`: mark format-string entries requiring placeholder safety (`%s`, `%d`, `%ju`, `%<PRIu64>`, etc.).
- Plural forms via `msgid_plural` + `msgstr[0]` / `msgstr[1]`.
- Obsolete translation marker appears at end: `#~ msgid ...` (deprecated string kept for reference).

### Coverage in this chunk
- `sys-utils`: `zramctl` errors and setup messages.
- `term-utils`: `agetty`, `mesg`, `script`, `scriptlive`, `scriptreplay`, `setterm`, `ttymsg`, `wall`, `write`.
- `text-utils`: `bits`, `col`, `colcrt`, `colrm`, `column`, `hexdump`, `more`, `pg`, `rev`, `ul`.
- Heavy concentration of option help blocks, interactive keybinding text, and terminal/session error diagnostics.

### Dependencies and integration role
- Depends on gettext/i18n pipeline at build/runtime (catalog compilation and locale lookup).
- Tight coupling to util-linux CLI UX: users running `LANG=de*` get these strings across many commands.
- Format-safety dependency on C call signatures: placeholder shape/order must stay compatible with source `printf` usage.

### Risks
- Placeholder mismatch risk in `c-format` entries can cause runtime formatting errors or broken output.
- Semantic drift risk in option help translations; e.g., at least one translation appears contradictory (`--show-issue` German text says “do not display” while English says “display ... and exit”).
- Terminology/typo inconsistencies (capitalization, spelling, mixed style) can reduce clarity in interactive tools.
- Large shared catalog means upstream string changes can silently invalidate older translations.

### Study notes
- Prioritize validation of all `c-format` entries in this range.
- Diff help-option translations against current upstream `msgid` semantics, especially negated options (`--no*`, `--show-*`, `--force`).
- Review interactive pager/help texts (`more`, `pg`, `script*`) for usability consistency since these are high-visibility user prompts.

