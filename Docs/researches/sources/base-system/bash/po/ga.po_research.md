# Research: sources/base-system/bash/po/ga.po

## Purpose
Irish (`ga`) GNU gettext translation catalog for Bash runtime messages, builtin help text, diagnostics, parser errors, and interactive shell feedback. It localizes user-facing strings emitted from core Bash C sources and builtin definition files.

## Important Symbols / Config
- Catalog header:
  - `Project-Id-Version: bash 5.0`
  - `POT-Creation-Date: 2025-04-22 09:37-0400`
  - `PO-Revision-Date: 2019-01-16 21:05+0000`
  - `Language: ga`
  - `Content-Type: text/plain; charset=UTF-8`
  - `Plural-Forms: nplurals=5; plural=n==1 ? 0 : n==2 ? 1 : (n>2 && n<7) ? 2 : (n>6 && n<11) ? 3 : 4;`
- Scale and composition (full-file scan):
  - ~613 `msgid` entries
  - 85 entries flagged `fuzzy`
  - 247 entries flagged `c-format`
  - 1 pluralized entry block (`msgid_plural` with `msgstr[0..4]`)
  - 21 obsolete entries (`#~ msgid ...`), plus related obsolete lines
- Heavily referenced source domains in comments (`#:`): `builtins.c`, `siglist.c`, `variables.c`, `builtins/common.c`, `jobs.c`, `subst.c`, `parse.y`, `expr.c`, `shell.c`.

## Dependencies
- GNU gettext toolchain (`msgfmt`, `xgettext`, merge/update workflow).
- Bash PO infrastructure in the same directory (`LINGUAS`, `bash.pot`, `Makevars`, `POTFILES.in`, `Rules-*`).
- Upstream message keys from Bash source and builtin `.def` files; key stability is required to preserve translation binding.

## Integration Role
- Source translation file used to generate locale-specific binary catalog (`ga.gmo`) during build/packaging.
- Loaded at runtime via locale selection (`LANG/LC_MESSAGES`) so Bash emits Irish text for matching message keys.
- Acts as the human-maintainable canonical text artifact; `.gmo` is the compiled deployment artifact.

## Risks
- Header freshness mismatch: template timestamp is 2025 while revision timestamp is 2019, indicating potential drift from current upstream message set.
- `fuzzy` entries can ship approximate/outdated wording if not reviewed.
- `c-format` entries carry placeholder-order/typing risk; translation mistakes can break diagnostics or produce malformed output.
- Obsolete blocks increase maintenance noise and can hide churn if not periodically pruned.

## Study Notes
- File is UTF-8 and translation-complete in structure (no empty active `msgstr` detected in scan).
- Contains both short diagnostics and long builtin help paragraphs; quality checks should include line wrapping and escaped-sequence fidelity.
- For contributor onboarding: prioritize auditing fuzzy entries and any keys tied to parser/signal/job-control paths where message precision affects debugging.
