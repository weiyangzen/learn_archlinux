# Research: sources/base-system/bash/po/ja.po

## Purpose
Japanese gettext catalog for GNU Bash. It localizes runtime diagnostics, parser/expansion errors, job-control text, signal names, and builtin usage/help output.

## File Identity
- Path: `sources/base-system/bash/po/ja.po`
- Type: GNU gettext message catalogue, UTF-8 text
- Size: 231141 bytes
- Lines: 6077
- Header highlights:
  - `Project-Id-Version: GNU bash 5.2-rc1`
  - `POT-Creation-Date: 2025-04-22 09:37-0400`
  - `PO-Revision-Date: 2024-05-31 07:41+0900`
  - `Language: ja`
  - `Plural-Forms: nplurals=1; plural=0;`

## Important Symbols / Config
- Core PO constructs: `msgid`, `msgstr`, `#:` source references, flags like `#, c-format`, `#, fuzzy`.
- Contains one pluralized entry (`msgid_plural` with `msgstr[0]`) consistent with Japanese single plural form.
- Includes extensive builtin synopsis/help strings from `builtins.c` plus low-level messages from parser, expander, redirection, and job-control code.
- Obsolete historical entries are retained with `#~` (translator context/provenance).

## Coverage Snapshot
- `msgfmt --statistics`: **511 translated, 89 fuzzy, 12 untranslated**.
- Parsed totals in this file: `msgid=613`, `msgstr=613`, `fuzzy=89`, `plural_entries=1`, `#~` obsolete lines present.
- High-frequency reference sources (top set):
  - `builtins.c` (dominant help/usage content)
  - `siglist.c` (signal names)
  - `variables.c`, `builtins/common.c`, `jobs.c`, `subst.c`, `parse.y`, `expr.c`, `shell.c`, `execute_cmd.c`.

## Dependencies
- Build-time gettext toolchain (`msgfmt`, `msgmerge`) and Bash `po/` integration.
- Runtime dependency on locale selection and libintl message lookup.
- Semantic coupling to upstream POT keys and C `printf` placeholders.

## Integration Role
- Non-executable asset in Bash i18n path.
- Drives Japanese UX for:
  - command errors and warnings,
  - builtin `help`/usage text,
  - parser/expansion diagnostics,
  - signal and job-status messages.

## Risks
- `fuzzy` and untranslated entries create mixed-language output.
- `c-format` entries are placeholder-sensitive; drift can break formatting or mistranslate argument semantics.
- Large builtin help blocks are prone to version drift (option list changes, new flags like `-E/-V/-I/-P` in some help texts).
- Some entries remain English by design/current state (e.g., warranty/free-software lines), which may be acceptable but should be intentional.

## Study Notes
- Validate regularly with:
  - `msgfmt --check --statistics sources/base-system/bash/po/ja.po`
  - `msgmerge` against latest `bash.pot`.
- Prioritize review of 89 fuzzy and 12 untranslated units, especially in frequently used paths (`builtins.c`, `parse.y`, `subst.c`, `jobs.c`).
- During updates, verify placeholder parity (`%s`, `%d`, positional formats like `%2$d`) and punctuation/quoting consistency used by Bash diagnostics.
