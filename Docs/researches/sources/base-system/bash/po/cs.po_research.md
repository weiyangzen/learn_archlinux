# Research: sources/base-system/bash/po/cs.po

## Purpose
This file is the Czech (`cs`) GNU gettext translation catalog for Bash user-facing strings. It localizes runtime diagnostics, parser/syntax errors, signal names, builtin usage/help text, and command descriptions shown by `help`, `type`, startup banners, and execution errors.

## File Metadata
- Path: `sources/base-system/bash/po/cs.po`
- Type: GNU gettext message catalog, UTF-8 text
- Size: 255,611 bytes
- Line count: 6,460
- Catalog header key values:
  - `Project-Id-Version: bash 5.3-rc2`
  - `POT-Creation-Date: 2025-04-22 09:37-0400`
  - `PO-Revision-Date: 2025-06-03 21:27+02:00`
  - `Language: cs`
  - `Plural-Forms: nplurals=3; plural=(n==1) ? 0 : (n>=2 && n<=4) ? 1 : 2;`

## Important Symbols / Configuration
- Gettext structure:
  - `msgid` (source string), `msgstr` (Czech translation), `msgid_plural` + `msgstr[0..2]` (plural forms).
  - Source references (`#:`) map each string back to C files (`parse.y`, `builtins/*.def`, `subst.c`, etc.).
  - Flags like `#, c-format` indicate format placeholders must stay compatible (`%s`, `%d`, `%c`, positional `%1$s` style).
- Translator comments and QA notes are present (`#`, `# TODO`, `# XXX`, `# FIXME`), documenting terminology decisions and uncertain areas.
- Obsolete translations (`#~ msgid` / `#~ msgstr`) are retained at the end for historical context and possible reuse.

## Dependencies
- Build/runtime i18n stack:
  - GNU gettext tooling and Bash locale loading (`LC_*`, `LANG`) select this catalog when Czech locale is active.
- Tight coupling to upstream source strings:
  - Any change in Bash msgids invalidates corresponding entries until refreshed by gettext update workflow.
- Formatting dependency:
  - `c-format` strings must preserve conversion tokens and safe ordering.

## Integration Role in Repository
- Located under `sources/base-system/bash/po/`, this is part of vendored/upstream Bash source localization assets.
- It contributes language-pack quality for Czech users, impacting:
  - Interactive shell usability (errors/help text).
  - Script debugging clarity in localized environments.
  - Correct terminology consistency across builtins and shell behavior docs.

## Risks / Maintenance Concerns
- Format-string risk:
  - Any placeholder mismatch or accidental edit can cause runtime formatting errors or misleading output.
- Drift risk:
  - Catalog header shows revision date later than POT creation date; upstream string churn requires periodic merge/update checks.
- Translation consistency risk:
  - Mixed terminology and typo-level issues can exist in a large file (e.g., occasional grammar/spelling inconsistencies), affecting UX quality.
- Obsolete entry accumulation:
  - `#~` block is useful history but can hide stale assumptions if reused without revalidation.

## Study Notes
- The catalog is broad, not limited to short errors; it includes extensive multi-line builtin help text for commands like `set`, `test`, `printf`, `complete`, `mapfile`, etc.
- Core semantic domains covered:
  - Parsing/syntax (`parse.y`), substitution (`subst.c`), job control (`jobs.c`), traps/signals (`trap.c`, `siglist.c`), redirection (`redir.c`), builtin interfaces (`builtins.c`, `*.def`).
- Plural handling is explicitly configured for Czech 3-form grammar and is already used in entries (e.g., help topic pluralization).
- Because this file is user-visible and high-volume, safest changes are minimal, mechanically validated, and checked with msgfmt/gettext QA in normal development workflows.
