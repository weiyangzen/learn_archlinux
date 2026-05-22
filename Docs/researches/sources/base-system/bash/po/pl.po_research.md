# Research: `sources/base-system/bash/po/pl.po`

## Purpose
This file is the Polish (`pl`) GNU gettext PO catalog for Bash user-facing messages, including runtime errors, diagnostics, and extensive builtin help text. It localizes Bash 5.3-era strings for users running with a Polish locale.

## Important symbols and configuration
- File type: GNU gettext message catalog (UTF-8 text).
- Size and scale:
  - 219930 bytes
  - 5818 lines
  - 613 PO entry blocks (including header)
- Header metadata:
  - `Project-Id-Version: bash 5.3-rc2`
  - `POT-Creation-Date: 2025-04-22 09:37-0400`
  - `PO-Revision-Date: 2025-06-06 20:29+0200`
  - `Language: pl`
  - `Plural-Forms: nplurals=3; plural=(n==1 ? 0 : n%10>=2 && n%10<=4 && (n%100<10 || n%100>=20) ? 1 : 2);`
- Formatting-sensitive entries:
  - 238 entries are marked `#, c-format` and must preserve conversion tokens (`%s`, `%d`, etc.).
- Pluralization:
  - 1 pluralized message (`msgid_plural` with `msgstr[0..2]`) using Polish 3-form rules.
- Translation state signals:
  - `msgfmt --statistics` reports `612 translated messages`.
  - No `fuzzy` or obsolete `#~` entries found.
  - One translator instruction comment (`#. TRANSLATORS:`) is present.

## Dependencies
- GNU gettext toolchain and conventions (`msgid`, `msgstr`, plural forms, flags).
- Bash source references in `#:` comments map strings to C and `.def` files (e.g., `builtins.c`, `variables.c`, `subst.c`, `jobs.c`).
- Build/runtime integration expects this catalog to be compiled (typically to `.mo`) and loaded via locale settings.

## Integration role in repository
- Serves as locale data for the Bash package under `sources/base-system/bash/po/`.
- Cross-cuts many Bash subsystems because referenced strings come from parser, builtins, job control, signal handling, expansion, and variable management paths.
- Highest reference concentration is around core command/builtin messaging (`builtins.c` and closely related files), indicating user-visible CLI UX impact.

## Risks and maintenance concerns
- Placeholder integrity risk: `c-format` entries can break output or crash formatting paths if `%` tokens drift from source strings.
- Semantic drift risk: Bash source/POT updates can invalidate old translations or introduce untranslated additions; this file tracks `bash 5.3-rc2` template generation.
- Plural edge-case risk: only one plural block exists, but plural logic correctness is critical in Slavic locales.
- Translator uncertainty markers: 6 `# ???` comments indicate historical ambiguity in selected terms.
- Help-text breadth: long multi-line builtin docs are prone to line-wrap and punctuation regressions that are hard to spot in quick reviews.

## Study notes
- This is a mature, near-complete catalog with broad coverage and no obvious structural corruption.
- The file contains both short diagnostics and very long documentation blocks (largest entry block is ~10k chars), so review workflows should include both machine checks (`msgfmt`) and focused human QA on long-form help text.
- For future diffs, prioritize:
  - new/changed `#, c-format` entries,
  - plural block consistency,
  - strings tied to frequently used builtins (`cd`, `declare`, completion commands, job control diagnostics).
