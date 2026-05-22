# Research: `sources/arch-packaging/pacman/src/pacman/po/ko.po`

## Purpose
Korean gettext catalog for Pacman command-line messages, covering transaction progress text, prompts, errors, and help content tied to Pacman source references.

## Important Symbols / Config
- File type: GNU gettext `.po` (UTF-8), 55,753 bytes, 1,987 lines.
- Header keys:
- `Project-Id-Version: Arch Linux Pacman package manager`
- `Report-Msgid-Bugs-To: https://gitlab.archlinux.org/pacman/pacman/-/issues`
- `POT-Creation-Date: 2025-11-01 17:34+1000`
- `Language: ko`
- `Plural-Forms: nplurals=1; plural=0;`
- Coverage and validation:
- `msgfmt --statistics`: 353 translated, 6 untranslated.
- `msgfmt -c -v`: parses successfully.
- Structure indicators:
- ~360 `msgid` entries.
- 8 pluralized entry groups.
- 359 `c-format` entries.

## Dependencies
- GNU gettext catalog format and tooling.
- Consumed through Meson i18n setup in `sources/arch-packaging/pacman/src/pacman/po/meson.build`.
- Reference map is aligned with Pacman command modules (`pacman.c`, `util.c`, `callback.c`, `sync.c`, `package.c`, etc.).

## Integration Role
Supplies Korean translations for domain `pacman` and directly affects terminal output readability during installs, upgrades, key handling, file conflict checks, and option usage/help display.

## Risks
- 3 non-empty untranslated msgids remain, including sandbox user switching and `DownloadUser` setup errors; these are operational error-path texts.
- Header `PO-Revision-Date` is stale (`2010-11-29`) and should not be used as real recency metadata.
- Format-string integrity currently passes checks; regressions can be introduced when source placeholders evolve.

## Study Notes
- No fuzzy entries were detected.
- Translation quality appears near-complete with limited gaps concentrated in newer security/sandbox-adjacent strings.
- Catalog includes both core pacman and `testpkg` messages.
