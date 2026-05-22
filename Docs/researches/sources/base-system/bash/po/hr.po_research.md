# Research: sources/base-system/bash/po/hr.po

## Purpose
Croatian (`hr`) GNU gettext translation catalog for GNU Bash user-facing strings (errors, warnings, builtin help text, and runtime diagnostics). It localizes upstream Bash message IDs into Croatian for CLI output and help/man-style builtin descriptions.

## Important Symbols / Config
- File type: GNU gettext `.po` (UTF-8), 212252 bytes, 5668 lines.
- Header metadata:
  - `Project-Id-Version: bash-5.3-rc2`
  - `POT-Creation-Date: 2025-04-22 09:37-0400`
  - `PO-Revision-Date: 2025-06-05 11:50-0700`
  - `Language: hr`
  - Croatian plural rule: `nplurals=3` with Slavic-style expression.
- Catalog structure:
  - 613 `msgid` entries (including header entry), 612 translated messages (`msgfmt --statistics`).
  - 238 entries flagged `c-format` (format-placeholder-sensitive).
  - 1 pluralized message (`msgid_plural` + `msgstr[0..2]`).
  - No `fuzzy` markers and no obsolete (`#~`) entries.

## Dependencies
- Consumed by GNU gettext tooling/runtime (`msgfmt`, libintl/gettext lookup path).
- Tied to Bash source extraction points via `#:` references, especially:
  - `builtins.c` (largest share), `siglist.c`, `variables.c`, `builtins/common.c`, `jobs.c`, `subst.c`, `parse.y`, `expr.c`, `shell.c`.
- Depends on placeholder and escape compatibility with upstream English msgids (`%s`, `%d`, `%c`, embedded newlines, quoting).

## Integration Role
- Acts as localization data for Bash build/package internationalization.
- Bridges translated output across core shell engine and builtins, including long-form `help` text blocks for commands like `cd`, `pwd`, `mapfile`, completion builtins, etc.
- Preserves runtime message context by mapping many source files and line references into one locale catalog.

## Risks
- Semantic translation risk exists even when syntax is valid. Example found:
  - English: `Return an unsuccessful result ... Always fails.`
  - Croatian translation states it always returns exit code `0` (success), which contradicts expected Bash `false` behavior.
- `c-format` safety risk: 238 format-sensitive entries require strict placeholder parity; accidental reorder/removal can cause runtime formatting issues.
- Long multiline help translations increase drift risk when upstream docs/options change between POT updates.

## Study Notes
- Operational quality is high from a tooling perspective (fully translated, no fuzzy/obsolete entries).
- Priority review targets:
  - Builtin behavior descriptions where correctness matters (`true`/`false`, exit-status semantics).
  - High-frequency modules (`builtins.c`, `variables.c`, `shell.c`) due to user impact.
  - Any string with `%` placeholders and escaped sequences.
- For future maintenance: run `msgfmt --check --statistics` and optionally semantic review on command behavior text, not only syntax.
