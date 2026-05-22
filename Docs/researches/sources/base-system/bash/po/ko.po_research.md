# Research: sources/base-system/bash/po/ko.po

## Purpose
Korean GNU gettext PO catalog for Bash user-facing strings. It localizes diagnostics, builtin help text, option errors, parser/runtime messages, and interactive shell output for Korean users.

## File Identity
- Path: `sources/base-system/bash/po/ko.po`
- Type: UTF-8 text PO file (`GNU gettext message catalogue text`)
- Size: 222,301 bytes
- Line count: 5,735
- Locale: `ko`
- Header project version: `bash-5.3-rc2`
- POT creation timestamp: `2025-04-22 09:37-0400`
- PO revision timestamp: `2025-06-04 11:25+0900`
- Plural rule: `nplurals=1; plural=0;`

## Important Symbols / Config
- PO header metadata:
  - `Project-Id-Version`, `PO-Revision-Date`, `Last-Translator`, `Language-Team`, `Language`, `Plural-Forms`.
- Entry structure:
  - `#: ...` source references tie messages to Bash C and builtins `.def` files.
  - `#, c-format` marks format-string-sensitive translations.
- Observed catalog stats (full-file scan):
  - `msgid=613`, `msgstr=612`
  - reference comment lines `#:`: `621`
  - flag lines `#, ...`: `246` (all counted `c-format` in this scan)
  - fuzzy flags: `0`
  - empty `msgstr ""` lines: `87` (includes multiline/metadata scaffolding; not necessarily untranslated effective entries)
- Includes active translations plus obsolete entries prefixed with `#~` near EOF.

## Dependencies
- Toolchain/runtime dependency: GNU gettext PO processing (`msgfmt`, `msgmerge`, Bash i18n loading).
- Upstream source coupling: string keys from Bash source files (examples in refs include `arrayfunc.c`, `bashline.c`, `builtins/*.def`, `shell.c`, `variables.c`).
- Depends on exact preservation of format placeholders (`%s`, `%d`, `%c`, positional forms like `%2$s`) and escape semantics.

## Integration Role
- Input to localization build flow producing compiled message catalogs (`.mo`/`.gmo`) used at runtime when locale is Korean.
- Acts as human-maintained translation layer synchronized against Bash POT updates.
- Provides translated long-form builtin documentation text (`msgid` blocks for help output), not just short errors.

## Risks
- Format-string mismatch risk in `c-format` entries can cause runtime formatting errors or corrupted output.
- Upstream drift risk: POT updates can introduce new/changed msgids; if not merged, Korean output may fallback to English or become partially stale.
- Quoting/escape fidelity risk (backticks, quotes, `\n`, shell syntax tokens) can alter readability or technical meaning.
- Obsolete (`#~`) accumulation can confuse maintenance if not periodically cleaned/triaged.

## Study Notes
- This is a modern Bash translation file (5.3-rc2 era), significantly newer than legacy catalogs in the same tree.
- Source references are dense and useful for targeted review: prioritize high-surface areas (`builtins/common.c`, parser/error paths, completion/line editing).
- For QA, run `msgfmt --check-format` and compare with upstream POT to detect placeholder and coverage regressions.
