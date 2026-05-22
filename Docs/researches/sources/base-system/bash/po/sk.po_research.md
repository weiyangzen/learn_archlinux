# Research: sources/base-system/bash/po/sk.po

## Purpose
Slovak GNU gettext catalog for Bash user-facing text. It localizes runtime diagnostics, parser errors, builtin help output, and informational strings emitted across core shell components.

## Important Symbols and Config
- Header metadata:
  - `Project-Id-Version: bash 4.2`
  - `POT-Creation-Date: 2025-04-22 09:37-0400`
  - `PO-Revision-Date: 2011-03-16 21:22+0100`
  - `Language: sk`
  - `Content-Type: text/plain; charset=utf-8`
  - `Plural-Forms: nplurals=3; plural=(n==1) ? 0 : (n>=2 && n<=4) ? 1 : 2;`
- Structural profile from full-file parse:
  - `6739` lines, `243070` bytes, UTF-8 gettext text.
  - `612` active translatable entries (excluding header entry).
  - `1` active pluralized message (`msgid_plural` in `builtins/help.def`).
  - `247` active `c-format` entries.
  - `144` active `fuzzy` entries.
  - `40` active entries with empty translation (`msgstr ""`).
  - `103` obsolete entries (`#~ msgid ...`) retained for history.

## Dependencies
- Depends on GNU gettext PO semantics (`msgid/msgstr`, `#, fuzzy`, `#, c-format`, `#:` source references).
- Consumed by Bash NLS/i18n runtime via compiled `sk.gmo` catalog.
- Strong coupling to many upstream files via references, especially `builtins.c`, `siglist.c`, `variables.c`, `builtins/common.c`, `jobs.c`, `subst.c`, `parse.y`, `shell.c`.

## Integration Role
- Locale boundary between Bash internal message IDs and Slovak end-user output.
- Covers short diagnostics and long-form builtin help pages (e.g., `mapfile`, `compopt`, `help`).
- Includes an obsolete block for translation memory; not part of active lookup path but useful for diffs and merge context.

## Risks
- Staleness risk: template creation date is 2025, but PO revision date is 2011, indicating long-term lag.
- Runtime UX fallback risk: `40` untranslated active entries will display English text under Slovak locale.
- Translation certainty risk: `144` fuzzy entries indicate many strings are flagged as approximate.
- Format safety risk: detected `c-format` mismatches where placeholder sets differ between source and translation, including entries referenced from `parse.y`, `shell.c`, `subst.c`, and `test.c`; this can corrupt diagnostics or produce incorrect formatted output.

## Study Notes
- Highest-impact review area is builtin/help text because `builtins.c` dominates references.
- The only active plural block is split across two entries (`"Shell commands matching keyword(s) `"` + following `"'\n\n"`), and the second fragment is currently untranslated.
- Recommended maintenance order:
  1. Fill empty active translations.
  2. Resolve fuzzy entries against current POT.
  3. Run `msgfmt --check-format` and repair placeholder mismatches.
  4. Re-review long help paragraphs for consistency and command-term accuracy.
