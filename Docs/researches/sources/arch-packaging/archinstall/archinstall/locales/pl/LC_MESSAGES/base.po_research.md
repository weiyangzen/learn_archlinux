# Research: sources/arch-packaging/archinstall/archinstall/locales/pl/LC_MESSAGES/base.po

## Purpose
`base.po` is the Polish gettext source catalog for archinstall. It defines human-maintained `msgid` -> `msgstr` mappings used to produce Polish runtime localization.

## Important Symbols / Config
- Header fields:
  - `Language: pl`
  - `Content-Type: text/plain; charset=UTF-8`
  - `X-Generator: Poedit 3.8`
  - `Last-Translator: Lena Pastwa <lena@lnps.me>`
- Structure metrics in this snapshot:
  - `msgid` entries: 690
  - `msgstr` entries: 690
  - `#, python-brace-format` flagged entries: 35
  - Obsolete entries (`#~ msgid`): 8
- Includes broad installer UX coverage: disk/partitioning, btrfs subvolumes/compression, LUKS/LVM, network modes, mirrors/repos, profiles/greeters, U2F/HSM, bootloader paths, validation/help prompts.

## Dependencies
- Upstream template dependency: `locales/base.pot` (via gettext merge workflow).
- Build dependency: compiled to `pl/LC_MESSAGES/base.mo` with gettext tools.
- Runtime dependency: consumed indirectly by Python gettext through compiled `.mo`.

## Integration Role
- Source-of-truth translation file for Polish locale maintenance and review.
- Participates in archinstall’s locale tree under standard gettext hierarchy; compilation output is what installer runtime actually loads.
- Keeps message parity with evolving installer features (e.g., seat access for multiple compositors, removable-media bootloader flow, parallel download settings, LVM modes).

## Risks
- Formatting safety risk on `python-brace-format` strings if placeholders diverge from code-side formatting contracts.
- Quality consistency risk: some translations show terminology/style inconsistency or likely typos, which can reduce UI clarity.
- Drift risk from obsolete entries and near-duplicate strings (newline/casing variants), increasing maintenance overhead and possible untranslated edge prompts.

## Study Notes
- Catalog is large and actively feature-aligned, indicating mature Polish support rather than partial translation.
- Maintenance priorities: placeholder validation, deduplication/normalization of near-duplicate prompts, and periodic merge against updated POT to minimize stale/obsolete entries.
