# Research: sources/arch-packaging/pacman/scripts/po/tr.po

## Purpose
Turkish (`tr`) gettext catalog for pacman shell scripts. It translates command feedback and help text across package build, key management, repository maintenance, and source/integrity helper flows.

## Important Symbols and Config
- Catalog format: GNU gettext `.po` (UTF-8 text).
- Header highlights:
  - `Project-Id-Version: Arch Linux Pacman package manager`
  - `POT-Creation-Date: 2025-11-01 20:25+1000`
  - `Language: tr`
  - `Plural-Forms: nplurals=2; plural=(n > 1);`
- Uses `#, sh-printf-format` on formatted strings; token ordering and count are significant for shell `printf` calls.
- Coverage metrics: `359 translated`, `18 untranslated`.
- File facts: 1,956 lines, 66,452 bytes, SHA-256 `7d425c15844724cf6c2356e8d23c2e7c3aaf41457a6f58708720d20dee52f323`.

## Dependencies
- Loaded through gettext mechanisms used by pacman script executables.
- Depends on updated POT extraction from `scripts/*.sh.in` and `scripts/libmakepkg/**/*.sh.in`.
- Functionally coupled to placeholder-preserving translations for diagnostics and usage text.

## Integration Role
- Locale pack for script-facing interaction, especially:
  - `scripts/makepkg.sh.in` (119 refs)
  - `scripts/pacman-key.sh.in` (77 refs)
  - `scripts/repo-add.sh.in` (63 refs)
  - VCS/integrity helper scripts in `scripts/libmakepkg`.
- Acts as a UX layer; missing translations degrade CLI continuity but not script control flow.

## Risks
- 18 untranslated messages create mixed Turkish/English output.
- Help/usage untranslated fragments may hurt discoverability for non-English users.
- Format-specifier integrity is a correctness risk if future edits are not validated with `msgfmt -c`.

## Study Notes
- No fuzzy/obsolete blocks observed.
- Untranslated examples include build-overwrite prompts, directory option help text, and specific keyring/import lines.
- Turkish plural rule here maps singular for `n <= 1`, plural otherwise (`n > 1`), matching catalog configuration.
