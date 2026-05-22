# Research: `sources/base-system/bash/po/ca.po`

## Purpose
Catalan (`ca`) GNU gettext translation catalog for Bash diagnostics, builtin help text, usage synopses, signal names, and runtime error strings. It localizes user-facing shell output for a broad set of subsystems (parser, expansions, job control, redirection, builtins, malloc/debug messages).

## Important Symbols / Config
- Catalog format: GNU gettext `.po` (UTF-8 text, 6257 lines, 221063 bytes).
- Header metadata (top-of-file):
  - `Project-Id-Version: bash-5.2-rc1`
  - `POT-Creation-Date: 2025-04-22 09:37-0400`
  - `PO-Revision-Date: 2022-07-06 20:08+0200`
  - `Language: ca`
  - `Plural-Forms: nplurals=2; plural=(n != 1)`
- Translation mapping primitives:
  - `msgid` / `msgstr` pairs
  - plural entries (`msgid_plural`, `msgstr[0]`, `msgstr[1]`)
  - formatting flags (`#, c-format`, `#, fuzzy`)
  - source references (`#:` `file:line`)
  - obsolete entries (`#~ msgid` / `#~ msgstr`)
- Quantitative signals from this snapshot:
  - `msgid=613`, `msgstr=614`
  - `fuzzy` flagged entries: `70`
  - obsolete messages: `18`
  - empty `msgstr` lines: `119` (includes intentional header/format placeholders; not all indicate missing localization)

## Dependencies
- Upstream Bash POT generation and message keys in C/`.def`/`.y` sources (e.g., `builtins/*.def`, `parse.y`, `subst.c`, `jobs.c`, `shell.c`).
- GNU gettext toolchain at build/release time (`msgfmt`, `msgmerge`, locale packaging conventions).
- Runtime locale resolution in Bash and system locale environment (`LANG`, `LC_*`).

## Integration Role
- Compiled to a binary catalog (`.mo`) and loaded when locale is Catalan.
- Directly controls UX quality for:
  - interactive help (`help`, builtin docs)
  - parser/syntax diagnostics
  - execution/runtime failure messages
  - job/signal/status text
- Acts as a high-surface compatibility layer: if upstream `msgid` strings change, this file must be merged/updated to preserve localization coverage.

## Risks
- Staleness mismatch: POT date is 2025 while PO revision is 2022; likely partial drift versus current message set.
- `fuzzy` entries may ship with uncertain wording and require reviewer confirmation.
- Some `msgstr` entries are empty, indicating untranslated or intentionally deferred strings (needs triage before release-quality localization).
- `c-format` strings must preserve format tokens (`%s`, `%d`, `%c`, etc.); translator edits can introduce runtime formatting faults if placeholders diverge.
- Long builtin help paragraphs increase merge-conflict and wrapping-fragility during upstream updates.

## Study Notes
- File contains both short diagnostics and very long builtin manual blocks; localization QA should test both command output and help pagination/readability.
- Includes legacy obsolete translations (`#~`) useful for historical context but not active at runtime.
- Presence of numerous `fuzzy` markers makes this file a priority target for localization review automation (`msgattrib --only-fuzzy`) and manual linguistic validation.
