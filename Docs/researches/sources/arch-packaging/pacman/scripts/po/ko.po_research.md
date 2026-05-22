# Research: `sources/arch-packaging/pacman/scripts/po/ko.po`

## Purpose
Korean (`ko`) GNU gettext catalog for pacman shell-side tooling (`makepkg`, `pacman-key`, `repo-add`, `pacman-db-upgrade`, and `libmakepkg` modules). It localizes runtime CLI/help/error text for packaging workflows.

## File Profile
- Type: UTF-8 GNU gettext `.po`
- Size: 69,380 bytes
- Length: 1,919 lines
- Domain context: `pacman-scripts`

## Important Symbols / Config
- Header metadata:
  - `Project-Id-Version: Arch Linux Pacman package manager`
  - `POT-Creation-Date: 2025-11-01 20:25+1000`
  - `Language: ko`
  - `Plural-Forms: nplurals=1; plural=0;`
- Formatting-sensitive entries:
  - `#, sh-printf-format` appears 202 times (placeholder ordering and `%s` fidelity are critical).
- Message volume:
  - 377 translatable source entries (excluding header)
  - 2 pluralized msgids

## Dependencies
- Produced/maintained against shell-script extraction keywords configured in `scripts/po/meson.build` (`_` and `_n` for shell).
- References align with script sources, highest concentration in:
  - `scripts/makepkg.sh.in` (119 refs)
  - `scripts/pacman-key.sh.in` (77 refs)
  - `scripts/repo-add.sh.in` (63 refs)
  - `scripts/libmakepkg/integrity/verify_signature.sh.in` (22 refs)

## Integration Role
At build/install/runtime, gettext resolves these `msgid -> msgstr` mappings when locale is Korean. This file directly affects user-facing diagnostics and option help text in pacman packaging scripts.

## Risks
- `msgfmt --statistics` reports `361 translated, 16 untranslated`.
- Untranslated items include operationally important strings in:
  - `scripts/makepkg.sh.in` option help (`--dir`)
  - `scripts/repo-add.sh.in` lock-retry options/errors
  - `scripts/libmakepkg/lint_*` validation errors for PKGBUILD metadata
  - `scripts/libmakepkg/source/fossil.sh.in` checkout validation message
- High `sh-printf-format` density means accidental placeholder drift can break output or produce misleading messages.

## Study Notes
- `msgfmt -c -o /dev/null` passes (syntax/format valid despite untranslated entries).
- No fuzzy flags and no obsolete (`#~`) entries were detected.
- Follow-up translation work should prioritize lint/error paths first, because these appear during failure handling where clarity is most important.
