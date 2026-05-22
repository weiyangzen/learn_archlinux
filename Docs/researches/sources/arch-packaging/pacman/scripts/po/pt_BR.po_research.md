# Research: sources/arch-packaging/pacman/scripts/po/pt_BR.po

## Purpose
Portuguese (Brazil) GNU gettext catalog for `pacman` shell-side tooling (`makepkg`, `pacman-key`, `repo-add`, `pacman-db-upgrade`, and `libmakepkg` modules). It localizes runtime/error/help text emitted by scripts under `scripts/`.

## Important Symbols And Config
- Catalog header:
- `Project-Id-Version: Arch Linux Pacman package manager`
- `Report-Msgid-Bugs-To: https://gitlab.archlinux.org/pacman/pacman/-/issues`
- `POT-Creation-Date: 2025-11-01 20:25+1000`
- `Language: pt_BR`
- `Plural-Forms: nplurals=3; plural=(n == 0 || n == 1) ? 0 : n != 0 && n % 1000000 == 0 ? 1 : 2;`
- Message primitives used throughout:
- `msgid`/`msgstr` pairs
- `msgid_plural` with `msgstr[0..2]` for pluralized output
- Flags like `#, sh-printf-format` for format-string checking
- Source bindings via `#:` comments to concrete script line numbers

## Dependencies
- GNU gettext toolchain (`msgfmt`, `msgmerge`, `xgettext`) for compile/update/validation.
- Runtime dependency on script domains referenced by `#:` lines, especially:
- `scripts/makepkg.sh.in` (largest share)
- `scripts/pacman-key.sh.in`
- `scripts/repo-add.sh.in`
- multiple `scripts/libmakepkg/*` modules.

## Integration Role
- Feeds translated messages into generated `.mo` artifacts consumed when pacman script locale resolves to `pt_BR`.
- Covers user-facing CLI output classes: usage text, dependency/build checks, signature/keyring operations, repository DB mutations, integrity/lint diagnostics.
- Keeps format placeholders consistent with shell `printf`-style calls (validated via `msgfmt -c`).

## Risks
- Coverage is high but not absolute: `msgfmt --statistics` reports `376 translated messages, 1 untranslated message`.
- The remaining untranslated entry is tied to `scripts/libmakepkg/lint_pkgbuild/arch.sh.in:91` and can cause English fallback in a validation path.
- Ongoing upstream POT churn can desync translations if not regularly merged.

## Study Notes
- File size and type observed: `69042 bytes`, UTF-8 gettext text.
- Structural counts observed:
- `378` `msgid` entries
- `0` fuzzy entries
- `0` obsolete (`#~`) entries.
- Validation check: `msgfmt -c -o /dev/null` passes cleanly.
