# Research: sources/base-system/bash/po/lt.po

## Purpose
- Lithuanian (`lt`) GNU gettext PO catalog for Bash user-facing text: runtime errors, warnings, signal names, builtin help/usage strings, and shell grammar messages.
- Provides localization for interactive shell UX and diagnostics without changing Bash execution logic.

## Important Symbols / Config
- Header metadata:
  - `Project-Id-Version: bash-4.0`
  - `POT-Creation-Date: 2025-04-22 09:37-0400`
  - `PO-Revision-Date: 2009-03-25 16:49+0200`
  - `Language: lt`
  - `Plural-Forms: nplurals=3; plural=(n%10==1 && n%100!=11 ? 0 : n%10>=2 && (n%100<10 || n%100>=20) ? 1 : 2);`
- Structure uses standard PO entries: `msgid`, `msgstr`, `#, c-format`, `#, fuzzy`, and obsolete `#~` records.
- Catalog content spans many Bash subsystems (e.g., `parse.y`, `execute_cmd.c`, `builtins/*.def`, `variables.c`, `jobs.c`, `redir.c`).

## Dependencies
- Consumed by gettext/libintl flow in Bash build/runtime.
- Coupled to Bash POT template generation from upstream source strings.
- Requires placeholder integrity for formatted strings (`%s`, `%d`, `%c`, etc.) and escaping compatibility for shell/help text.

## Integration Role
- Maps English source strings to Lithuanian output shown in:
  - command-line diagnostics
  - builtin `help` and usage text
  - job/signal/process status lines
  - parser/syntax errors and expansion failures
- Acts as a data layer in i18n packaging; updates generally come from merge/sync with newer POT and translator revision cycles.

## Risks
- Staleness mismatch is significant: POT date is 2025 while PO revision is 2009.
- Coverage gaps observed:
  - `fuzzy` entries: 131
  - empty `msgstr ""` entries: 221
  - obsolete `#~` lines: 263
- High-volume untranslated or fuzzy help text can cause mixed-language UX (English fallback + partial Lithuanian).
- Potential formatting hazards if fuzzy/legacy translations drift from current placeholders or semantic meaning in updated Bash messages.
- Obsolete blocks increase maintenance noise and can mislead reviewers during manual edits.

## Study Notes
- File is plain UTF-8 gettext text, size `153171` bytes, `4899` lines.
- Estimated active entry count from quick scan stats: ~613 `msgid` / 612 `msgstr` records (plus obsolete history entries).
- Modern Bash areas present in source references (nameref, coproc, newer completion/help content), but many related Lithuanian strings are still untranslated.
- Best next maintenance sequence:
  1. run `msgmerge` against current POT,
  2. prioritize high-impact runtime diagnostics and builtin usage blocks,
  3. clear/confirm `fuzzy` markers,
  4. run gettext validation (`msgfmt --check`) in CI.
