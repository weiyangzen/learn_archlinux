# Research: `sources/base-system/bash/po/it.po`

## Purpose
Italian GNU gettext translation catalog for Bash user-facing strings (errors, diagnostics, builtin usage/help text, and completion messages). It localizes runtime and help output emitted from Bash C sources and builtin definition files.

## File Identity
- Path: `sources/base-system/bash/po/it.po`
- Type: GNU gettext PO, UTF-8 text
- Size: 221,411 bytes
- Length: 5,857 lines
- Locale: `Language: it`

## Important Header Config
- `Project-Id-Version: bash-5.3-rc2`
- `POT-Creation-Date: 2025-04-22 09:37-0400`
- `PO-Revision-Date: 2025-06-16 11:00+0000`
- `Last-Translator: Luca Vercelli <luca.vercelli.to@gmail.com>`
- `Language-Team: Italian <tp@lists.linux.it>`
- `Plural-Forms: nplurals=2; plural= (n != 1)`
- Generator metadata indicates Loco platform usage (`X-Generator`, `X-Loco-*`).

## Important Symbols / Structures
- Core PO tokens: `msgid`, `msgstr`, `#:` references, `#, c-format`, `#, fuzzy`, plural `msgid_plural` + `msgstr[0..1]`.
- Source references (`#:`) map each string back to Bash implementation files, enabling traceability from translation to code.
- Format-sensitive entries are heavily marked `c-format` and must preserve `%` placeholders.

## Coverage and Quality Signals
- `msgfmt -cv` result: `611 translated messages, 1 fuzzy translation.`
- One fuzzy entry at `builtins.c:237` (`compgen [-V varname] ...`), carried from a prior `nomevar` wording.
- Plural handling present and configured for Italian; observed plural entry around shell keyword completion text (`msgid_plural` with `msgstr[0]`, `msgstr[1]`).
- No compile-time format errors from gettext validation in this workspace run.

## Dependency and Integration Role
- Consumed by gettext/libintl lookup at runtime when Bash runs in Italian locale.
- Couples to many Bash modules via `#:` references; highest concentration includes:
  - `builtins.c` (dominant)
  - `siglist.c`, `variables.c`, `builtins/common.c`, `jobs.c`, `subst.c`, `parse.y`, `expr.c`, `shell.c`, `execute_cmd.c`
- Integration impact: translation drift appears when upstream English strings change in referenced modules; fuzzy tags are the first drift indicator.

## Risks
- Placeholder integrity risk in `c-format` strings if translators alter `%s/%d/%c` sequencing or count.
- Terminology consistency risk across long builtin help blocks (many multi-line command docs).
- Fuzzy entry risk: one command synopsis (`compgen`) may be slightly stale relative to current option naming (`varname` vs historical localized term).
- Potential punctuation/quoting inconsistency (mixed backticks/ASCII quotes/angled quotes in translations) can affect stylistic coherence, though not usually functionality.

## Study Notes
- This file is not code logic, but it is release-critical for UX in `it` locale.
- Fast maintenance workflow:
  1. Regenerate POT from current Bash sources.
  2. Merge with `msgmerge`.
  3. Resolve fuzzy entries first, especially command synopses.
  4. Run `msgfmt -cv` before packaging.
- For future audits, prioritize entries referenced from `builtins.c` and `builtins/*.def` because they drive most user help text surfaces.
