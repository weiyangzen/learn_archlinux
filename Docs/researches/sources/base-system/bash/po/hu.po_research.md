# Research: `sources/base-system/bash/po/hu.po`

## Purpose
Hungarian (`hu`) GNU gettext catalog for Bash runtime/user-facing text. It localizes diagnostics, help/man-style builtin descriptions, signal names, parser/runtime errors, and status messages emitted across Bash core and builtins.

## Important symbols and config
- File type: UTF-8 gettext PO catalog.
- Header metadata:
  - `Project-Id-Version: bash 5.0`
  - `POT-Creation-Date: 2025-04-22 09:37-0400`
  - `PO-Revision-Date: 2019-11-16 17:58+0100`
  - `Language: hu`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Structural counts (from local parsing):
  - ~6100 lines, 216902 bytes
  - `msgid`: 613
  - `msgstr`: 612
  - non-empty `msgstr`: 490
  - empty `msgstr`: 122
  - fuzzy entries: ~94-95
  - obsolete (`#~`) lines present (58 lines)
- Uses format-checked entries (`#, c-format`) heavily; placeholder fidelity is critical (`%s`, `%d`, `%c`, `%lu`, etc.).

## Dependencies
- Upstream Bash source message producers referenced via `#:` comments, mainly:
  - `builtins.c`, `builtins/*.def`, `builtins/common.c`
  - `parse.y`, `subst.c`, `expr.c`, `shell.c`, `execute_cmd.c`, `jobs.c`, `variables.c`, `siglist.c`, `redir.c`, `error.c`
  - allocator/network/support files (`lib/malloc/*`, `lib/sh/*`, `xmalloc.c`, etc.)
- Build/runtime dependency: gettext toolchain (`msgfmt`, locale resolution via `LC_MESSAGES`/locale env).

## Integration role
- Acts as localization payload consumed by Bash i18n at runtime (compiled `.mo` downstream).
- Covers both short errors and long builtin help bodies, so it influences:
  - CLI UX clarity for Hungarian users.
  - Script/operator troubleshooting quality.
  - Consistency of translated documentation shown by `help` and builtin usage output.
- Cross-cutting across shell parser, execution, completion, job control, arithmetic evaluation, redirection, traps, and signals.

## Risks and maintenance concerns
- Staleness risk: header shows 2025 POT template vs 2019 PO revision; many messages are untranslated/fuzzy.
- Quality risk from fuzzy/partial updates:
  - semantic drift in option docs/help text,
  - mismatches in technical terms,
  - possible ambiguity in operational errors.
- Formatting risk: any placeholder/order mismatch in `c-format` strings can cause runtime formatting failures or misleading output.
- Coverage risk: empty translations leave English fallback, yielding mixed-language output.
- Legacy clutter: obsolete entries indicate translation history debt and potential maintainer confusion.

## Study notes
- Message density is highest in builtin help/usage and shell diagnostics, making this file high leverage for user experience.
- Notable untranslated pockets include several modern/extended diagnostics (e.g., some regex/function-substitution and newer builtin help variants).
- For future upkeep, prioritize:
  1. `#, fuzzy` entries with command semantics.
  2. Empty `msgstr` for high-frequency runtime diagnostics.
  3. `c-format` entries requiring strict placeholder validation.
