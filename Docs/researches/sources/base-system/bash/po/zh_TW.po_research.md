# Research: sources/base-system/bash/po/zh_TW.po

## Purpose
Traditional Chinese (`zh_TW`) GNU gettext catalog for Bash user-facing text: runtime diagnostics, parser/runtime errors, signal names, builtin usage synopses, and long-form `help` documentation blocks.

## Important Symbols / Config
- File type/encoding: GNU gettext PO, UTF-8 text.
- Header metadata:
  - `Project-Id-Version: bash 5.2-rc1`
  - `POT-Creation-Date: 2025-04-22 09:37-0400`
  - `PO-Revision-Date: 2023-02-09 00:40+0800`
  - `Language: zh_TW`
  - `Plural-Forms: nplurals=1; plural=0;`
  - `X-Generator: Poedit 3.2.2`
- Message status (validated with `msgfmt --statistics`):
  - `533 translated`
  - `69 fuzzy`
  - `10 untranslated`
- Format-string safety: `msgfmt -cv` succeeds (no format placeholder validation errors).
- Coverage hotspots from `#:` source refs:
  - `builtins.c` (builtin synopsis/help text), `siglist.c` (signal names), `variables.c`, `builtins/common.c`, `jobs.c`, `subst.c`, `parse.y`, `expr.c`, `shell.c`.
- One pluralized entry (`builtins/help.def` keyword(s) help listing), aligned to zh_TW single plural form.

## Dependencies
- Consumed by Bash i18n pipeline (`gettext`/`libintl`) after PO->MO compilation.
- Coupled to upstream Bash source strings and line refs (`arrayfunc.c`, `parse.y`, `builtins/*.def`, etc.), so POT refreshes directly affect this file.
- Maintained through standard gettext tooling (`msgfmt`, `msgattrib`, PO editors such as Poedit).

## Integration Role
- Provides localized UX for interactive shell usage and scripting diagnostics under `zh_TW` locale.
- Bridges core execution paths (parser, redirection, expansion, job control, variables, builtins) to localized output.
- Includes both terse runtime errors and extensive builtin manuals shown by `help`.

## Risks
- Staleness risk: header revision date (`2023-02-09`) is significantly older than POT creation date (`2025-04-22`), matching current backlog (`69 fuzzy`, `10 untranslated`).
- Some fuzzy entries are semantically sensitive short errors (for example `cannot open` currently mapped to a mismatched translation meaning "cannot suspend"), which can mislead users.
- Untranslated items include practical diagnostics and docs (e.g., regex errors, lvalue assignment errors, buffered stream creation errors, `! PIPELINE` help text), causing mixed-language output.
- Obsolete `#~` block exists near file end (historical strings retained); harmless at runtime but adds maintenance noise.

## Study Notes
- Catalog structure is two-phase:
  - early/mid sections: operational diagnostics and parser/runtime errors;
  - later large block: builtin command synopsis + full `help` prose paragraphs.
- `c-format` entries are numerous and currently format-valid; keep this check in CI when updating translations.
- Highest-value follow-up for quality: resolve untranslated 10 entries first, then de-fuzzy short high-frequency diagnostics (`cannot execute`, `command not found`, `cannot open`, arithmetic/parse errors) before long help prose.
