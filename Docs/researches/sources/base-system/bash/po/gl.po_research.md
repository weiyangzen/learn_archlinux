# Research: sources/base-system/bash/po/gl.po

## Purpose
- Galician (`gl`) GNU gettext translation catalog for Bash runtime/user-facing strings.
- Localizes diagnostics, parser/runtime errors, job-control messages, signal names, builtin usage lines, and long-form `help` text.
- Serves as language payload consumed by Bash i18n at build/install/runtime when locale is `gl`.

## Important Symbols / Config
- Header metadata:
  - `Project-Id-Version: bash 4.2`
  - `POT-Creation-Date: 2025-04-22 09:37-0400`
  - `Language: gl`
  - `Content-Type: text/plain; charset=UTF-8`
  - `Plural-Forms: nplurals=2; plural=(n!=1);`
- Source references map each message to upstream C/yacc locations (e.g., `builtins/*.def`, `parse.y`, `execute_cmd.c`, `subst.c`, `variables.c`).
- Flags in catalog:
  - `#, fuzzy` marks uncertain/outdated translations.
  - Obsolete blocks retained as `#~` historical entries.
- Format-bearing messages rely on exact placeholder compatibility (`%s`, `%d`, `%c`, `%zu`, escaped sequences, multiline help blocks).

## Dependencies
- GNU gettext toolchain semantics (`msgid`/`msgstr`, plural forms, fuzzy markers).
- Bash source string extraction/update workflow (`POT` refresh -> PO merge).
- Runtime locale machinery (`setlocale`, message catalogs, environment locale variables).

## Integration Role
- This file is the Galician locale surface for Bash internals and builtins.
- It directly affects:
  - CLI error comprehensibility for Galician users.
  - Help/usage correctness for option sets introduced in newer Bash versions.
  - Consistency between parser/runtime behavior and presented localized text.
- Acts as a long-lived translation artifact bridging old translator history with newer upstream message additions.

## Risks
- Translation drift is significant:
  - Active entries: `612`
  - Fuzzy entries: `115`
  - Untranslated entries (`msgstr ""`): `82`
  - Obsolete blocks: `19`
- Header/version mismatch risk: file claims `bash 4.2`, while catalog includes much newer strings and 2025 copyright-era messages.
- Some fuzzy translations appear semantically stale versus updated English msgids (new flags/options, changed wording), which can mislead users.
- In localized diagnostics, placeholder and grammar mismatches can create confusing or malformed output if not validated with `msgfmt --check`.
- Mixed orthographic quality (legacy variants/typos) indicates need for editorial pass before release-grade UX.

## Study Notes
- The file is text UTF-8 and fully readable; no binary handling needed.
- Coverage spans almost all Bash subsystems (parser, evaluator, job control, redirection, completion, builtins, allocator/debug paths).
- Large untranslated segment density is concentrated in long builtin help blocks and newer features (`wait -n/-p`, completion options, advanced attributes), suggesting merge without full retranslation.
- Recommended follow-up for maintainers:
  - run `msgfmt -c` and targeted placeholder audits,
  - prioritize high-frequency runtime errors first,
  - then modernize builtin help sections to match current option sets.
