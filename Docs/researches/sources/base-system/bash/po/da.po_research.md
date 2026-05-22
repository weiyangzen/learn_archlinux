# Research: sources/base-system/bash/po/da.po

## Purpose
- Danish (`da`) GNU gettext catalog for Bash user-facing text: diagnostics, parser/runtime errors, job-control output, signal names, and builtin usage/help text.
- Provides localization coverage across Bash core and builtins so Danish users get translated CLI feedback and help.

## Important Symbols and Configuration
- Header metadata:
  - `Project-Id-Version: bash 4.2`
  - `POT-Creation-Date: 2025-04-22 09:37-0400`
  - `PO-Revision-Date: 2011-03-18 01:36+0100`
  - `Language: da`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Entry structure used throughout:
  - `#:` source references (e.g., `builtins.c`, `parse.y`, `subst.c`, `jobs.c`)
  - flags such as `#, c-format` and `#, fuzzy`
  - `msgid`, `msgstr`, `msgid_plural`/`msgstr[n]`
- Coverage characteristics observed in file:
  - 1 pluralized entry (`msgid_plural`)
  - Extensive formatted strings (`c-format`) with placeholders (`%s`, `%d`, `%c`, etc.)
  - Obsolete history retained via `#~ msgid` blocks near end of file

## Dependencies
- Build/runtime tooling:
  - GNU gettext toolchain (`msgfmt`, `xgettext`-style catalogs)
- Source-coupling:
  - Tied to message keys emitted by Bash C sources and generated parser (`parse.y`)
  - Most-referenced components include `builtins.c`, `siglist.c`, `variables.c`, `builtins/common.c`, `jobs.c`, `subst.c`

## Integration Role
- Input artifact for localization compilation (typically `.po` -> `.gmo/.mo`) during packaging/build.
- Loaded when locale resolves to Danish; maps original English `msgid` text to Danish output.
- Acts as compatibility layer across Bash features: shell options/help, command completion help, arithmetic/parser errors, redirection/process-substitution diagnostics, job-control messages.

## Risks
- **Staleness mismatch**: header shows old translation revision (`2011`) while template date is `2025-04-22`; indicates major upstream drift.
- **Coverage debt**: `msgfmt --statistics` reports `408 translated`, `160 fuzzy`, `44 untranslated`.
- **Potential runtime UX inconsistency**:
  - Fuzzy entries may be semantically outdated after upstream msgid changes.
  - Untranslated entries will surface English text in Danish locale.
- **Format-string safety risk during updates**: many `c-format` entries require strict placeholder parity with `msgid`.

## Study Notes
- File size and type: `210866` bytes, UTF-8 gettext catalog, ~6295 lines.
- Reference breadth: `621` location-reference lines spanning about `73` distinct source components, dominated by builtin/help and diagnostics.
- Catalog includes both short errors (e.g., redirection, parsing, fd issues) and long procedural help docs for builtins; this mixed content increases maintenance complexity.
- Obsolete section (`#~`) preserves historical messages and can be pruned or refreshed during catalog maintenance cycles.
