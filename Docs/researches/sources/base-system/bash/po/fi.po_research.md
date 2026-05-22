# Research: `sources/base-system/bash/po/fi.po`

## Purpose
Finnish GNU gettext catalog (`fi`) for Bash user-facing strings: runtime diagnostics, builtin usage/help text, option docs, and signal/status messages. It localizes output from many Bash subsystems (parser, expansion, redirection, jobs, builtins, memory/debug paths).

## Important symbols/config
- PO header fields:
  - `Project-Id-Version: bash-4.0`
  - `POT-Creation-Date: 2025-04-22 09:37-0400`
  - `Language: fi`
  - `Content-Type: text/plain; charset=utf-8`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Uses standard gettext structure: `msgid`, `msgstr`, plural pairs (`msgid_plural` + `msgstr[0/1]`), flags like `#, c-format` and `#, fuzzy`.
- Includes historical/disabled entries via `#~` obsolete records near file end.

## Dependencies
- Build/runtime i18n toolchain: GNU gettext PO->MO flow.
- Source references embedded in comments point to Bash C sources (e.g., `builtins/*.def`, `parse.y`, `subst.c`, `jobs.c`, `shell.c`, `version.c`).
- Correct runtime behavior depends on format placeholder parity (`%s`, `%d`, `%c`, `%zu`, etc.) and plural handling.

## Integration role
- Consumed by Bash localization pipeline to produce Finnish locale catalogs.
- Directly affects end-user CLI UX: help output, error diagnostics, job control messages, and builtin usage strings.
- Tracks upstream command signature/help changes (many strings include newer options and updated docs).

## Risks
- Coverage lag vs newer POT: notable untranslated entries (`msgstr ""`) and many `fuzzy` entries may produce English fallback or stale wording.
- Header/version mismatch (`Project-Id-Version` old vs 2025 POT date) indicates long-lived catalog with incremental updates.
- Formatting safety risk in translations with `c-format`: any placeholder drift can break output or crash formatting paths.
- Terminology consistency risk: some entries still reflect older option sets/descriptions.

## Study notes
- File facts: UTF-8 gettext text, `206672` bytes, `6121` lines.
- Quick catalog stats from local parse:
  - `msgid`: 613
  - `msgstr`: 612
  - `fuzzy` markers: 159
  - empty `msgstr`: 153
  - obsolete `#~` lines: 66
- Large portion is builtin long-form help text; this file is high-impact for command discoverability and supportability in Finnish locales.
