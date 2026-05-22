# Research: `sources/arch-packaging/pacman/src/pacman/po/sv.po`

## Purpose
Swedish (`Language: sv`) gettext catalog for pacman CLI, covering transaction lifecycle messages, package metadata labels, help text, and diagnostics across pacman subcommands.

## Important symbols/config
- File type: UTF-8 `.po`, size `53687` bytes.
- Header highlights:
  - `Project-Id-Version: Arch Linux Pacman package manager`
  - `POT-Creation-Date: 2025-11-01 17:34+1000`
  - `Language: sv`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Coverage metrics: `354 translated`, `5 untranslated` messages.
- Structural metrics: `360 msgid`, `364 source-reference lines`, `8 plural entries`, `359 c-format entries`.
- Provenance checksum: `sha256 d84a33fe1d6645ea640eb0faa7bfa708a9d61490e27cbfb2c79fa0c8d6dd354f`.

## Dependencies
- GNU gettext runtime/compilation and strict placeholder parity for `c-format` entries.
- Tight coupling to pacman source strings from modules such as `pacman.c`, `util.c`, `callback.c`, `sync.c`, `conf.c`, `package.c`, and `pacman-conf.c`.

## Integration role
High-completeness Swedish localization used in normal and error flows. This file is near-current and operationally broad, reducing fallback-to-English incidence.

## Risks
- Remaining untranslated entries include operationally relevant diagnostics (not only cosmetic help), notably:
  - `problem setting DownloadUser '%s' (user does not exist)` (`conf.c:972`)
  - `package group '%s' was not found` (`sync.c:368`)
- Some `msgstr ""` values are due to plural/header structure and not necessarily untranslated messages; message-level stats should remain source of truth.
- Ongoing POT churn may regress coverage if not routinely reconciled.

## Study notes
- No fuzzy/obsolete entries detected.
- Swedish catalog appears actively maintained with broad modern coverage; remaining gaps are narrow and suitable for targeted completion.
