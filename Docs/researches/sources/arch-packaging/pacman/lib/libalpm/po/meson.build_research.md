# Research: sources/arch-packaging/pacman/lib/libalpm/po/meson.build

## Purpose
Defines Meson gettext integration for `libalpm` translations in this directory.

## Important Symbols / Config
- File type: ASCII text, 411 bytes.
- Core call: `i18n.gettext('libalpm', args: [...])`.
- Key extraction/config args:
  - `--directory=@0@` with `meson.current_source_dir()`
  - Bug address: `--msgid-bugs-address=https://gitlab.archlinux.org/pacman/pacman/-/issues`
  - Copyright holder string
  - `--language c`
  - Keywords/flags:
    - `--keyword=_` + `--flag=_:1:c-format`
    - `--keyword=_n:1,2` + `--flag=_n:1:c-format` + `--flag=_n:2:c-format`

## Dependencies
- Meson i18n module (`i18n.gettext`).
- Source uses `_` and `_n` macros/functions for extraction.
- Downstream gettext tooling (`xgettext`, `msgfmt`) during build pipeline.

## Integration Role
- Canonical bridge between `libalpm` C sources and `.po` catalogs in this directory.
- Establishes how translatable strings are discovered and annotated for format checking.

## Risks
- If code introduces new translation wrappers not listed as keywords, strings will not be extracted.
- Incorrect `c-format` flags can hide or misreport placeholder problems at localization time.
- Hardcoded bug-report/copyright metadata must be kept current with project governance.

## Study Notes
- Small but high-leverage build file; changes affect all locale catalogs.
- Explicit `_n` dual-argument flags indicate plural-aware formatting expectations.
