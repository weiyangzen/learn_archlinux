# Research: `sources/arch-packaging/pacman/scripts/po/el.po`

## Purpose
Greek (`el`) GNU gettext catalog for pacman shell-side tooling. It translates command help, warnings, errors, and validation/lint messages across core packaging scripts.

## Important symbols and config
- File type/encoding: GNU gettext `.po`, UTF-8.
- Header metadata:
  - `Project-Id-Version: Arch Linux Pacman package manager`
  - `POT-Creation-Date: 2025-11-01 20:25+1000`
  - `Language: el`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Format-sensitive entries: `#, sh-printf-format` count is 202.
- Entry stats:
  - `msgid`: 378
  - `msgstr`: 380
  - `msgid_plural`: 2
  - `msgfmt --statistics`: 358 translated, 19 untranslated, 0 fuzzy

## Dependencies
- Uses gettext toolchain semantics and is validated by `msgfmt`.
- Source linkage is to the same pacman script surfaces as other locales (`makepkg`, `pacman-key`, `repo-add`, `libmakepkg` submodules).
- Maintainer/translation flow references Transifex team URL for `el`.

## Integration role
- Supplies Greek localization for shell script UX and diagnostics across package build, repository DB mutation, keyring/signature verification, and lint passes.
- Main reference hotspots:
  - `scripts/makepkg.sh.in` (119)
  - `scripts/pacman-key.sh.in` (77)
  - `scripts/repo-add.sh.in` (63)
- Participates in user-facing correctness where output text is operationally meaningful (lock contention, signature trust failures, package lint constraints).

## Risks
- 19 untranslated messages remain, spanning critical operator/developer diagnostics:
  - fatal command error format strings,
  - signature verification/trust failures,
  - lock retry messaging,
  - multiple `libmakepkg` lint constraints (`arch`, `xdata`, package function variable checks),
  - fossil checkout validation text.
- High placeholder density in untranslated/translated diagnostics increases risk of runtime-format mismatches if edits are careless.
- `Last-Translator` metadata is old (2014) compared with newer source template date, suggesting potential maintenance lag.

## Study notes
- Coverage is materially lower than `de` and `en_GB` and leaves several debugging-path messages in English.
- Untranslated set is concentrated in advanced/edge diagnostic paths, not only cosmetic help text.
- Recommended future work: prioritize strings tied to signature trust, lock acquisition, and PKGBUILD linting for highest operational impact.
