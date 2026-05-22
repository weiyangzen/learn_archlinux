# Research: `sources/base-system/bash/po/bash.pot`

## Purpose
GNU gettext template (`.pot`) for Bash localization. It is the canonical catalog of untranslated UI/diagnostic/help strings extracted from Bash sources, used to generate and refresh language-specific `.po` files.

## Important Symbols / Config
- Header template fields (empty placeholders): `Project-Id-Version`, `PO-Revision-Date`, `Language`, `Content-Type: ... charset=CHARSET`, `Plural-Forms`.
- Template timestamp: `POT-Creation-Date: 2025-04-22 09:37-0400`.
- gettext entry primitives:
  - `msgid` (source text), `msgstr` (translation slot)
  - `msgid_plural` + indexed `msgstr[n]` for pluralization
  - `#:` source-location comments (e.g., `parse.y`, `subst.c`, `builtins/*.def`, `shell.c`)
  - `#, c-format` flags for printf-style placeholder validation
- Structural scale observed in this file:
  - `msgid`: 613
  - `msgid_plural`: 1
  - `#, c-format`: 238
  - reference blocks (`#:`): 621

## Dependencies
- Upstream Bash source tree (string extraction origins): `builtins.c`, `parse.y`, `subst.c`, `jobs.c`, `siglist.c`, `variables.c`, `expr.c`, `shell.c`, and many others.
- gettext toolchain lifecycle (implied): extraction/merge (`xgettext`/`msgmerge`) and compilation (`msgfmt`) for runtime catalogs.
- Translator tooling must preserve format placeholders and escape sequences.

## Integration Role
- Source-of-truth template under `sources/base-system/bash/po/` for all locale translation updates.
- Bridges C/parser/builtin source messages to distributable translated message catalogs.
- Contains both short diagnostics and long builtin help text; therefore directly affects end-user shell UX across locales.

## Risks
- `c-format` placeholder mismatch risk (`%s`, `%d`, etc.) can cause malformed runtime messages.
- Quoting/escaping risk in shell-heavy strings (backticks, quotes, escapes) can degrade meaning if translated incorrectly.
- Staleness risk if template is not regenerated when source strings change, causing missing or obsolete translations.
- Header placeholders (`CHARSET`, `Plural-Forms`) must be correctly resolved in downstream `.po` files.

## Study Notes
- High-density message sources by reference count are led by `builtins.c` (builtin synopsis/help), then `siglist.c`, `variables.c`, `builtins/common.c`, `jobs.c`, `subst.c`, and `parse.y`.
- Content coverage includes:
  - parser/syntax diagnostics
  - expansion/substitution errors
  - job control and signal status strings
  - builtin command usage and extensive help paragraphs
  - shell/version/license informational output
- For behavior research, this file is a fast index of user-visible contract text across Bash subsystems.
