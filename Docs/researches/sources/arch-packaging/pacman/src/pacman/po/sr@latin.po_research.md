# Research: `sources/arch-packaging/pacman/src/pacman/po/sr@latin.po`

## Purpose
Serbian Latin-script (`Language: sr@latin`) gettext catalog for pacman. Functionally mirrors the Serbian locale coverage while serving users preferring Latin orthography.

## Important symbols/config
- File type: UTF-8 `.po`, size `51073` bytes.
- Header highlights:
  - `Project-Id-Version: Arch Linux Pacman package manager`
  - `POT-Creation-Date: 2025-11-01 17:34+1000`
  - `Language: sr@latin`
  - `Plural-Forms: nplurals=3; plural=(n%10==1 && n%100!=11 ? 0 : n%10>=2 && n%10<=4 && (n%100<10 || n%100>=20) ? 1 : 2);`
- Coverage metrics: `302 translated`, `57 untranslated` messages.
- Structural metrics: `360 msgid`, `364 source-reference lines`, `8 plural entries`, `359 c-format entries`.
- Provenance checksum: `sha256 df4e7a203c06fe6d660457e6220c05898d43c740687a405f9e88c85f012f63eb`.

## Dependencies
- GNU gettext plural and format-string correctness requirements.
- Same pacman source modules as other locale catalogs, especially `pacman.c`, `util.c`, `callback.c`, `sync.c`, `conf.c`, `check.c`, plus `pacman-conf.c` and `testpkg.c`.

## Integration role
Acts as the Latin-script variant in the pacman i18n matrix. It should provide equivalent semantic coverage to `sr.po` while differing only by script and lexical choice.

## Risks
- Untranslated backlog matches `sr.po` almost exactly (same high-impact missing strings), including conflict confirmations, PGP key prompts, checksum errors, sandbox/download-user diagnostics, and `pacman-conf`/`testpkg` sections.
- If `sr` and `sr@latin` drift unevenly, users may receive inconsistent guidance across script preference despite identical operations.
- Stale translator metadata relative to POT update suggests synchronization debt.

## Study notes
- No fuzzy or obsolete markers found.
- Priority remediation is shared with `sr.po`; these two files should be updated in lockstep to avoid script variant divergence.
