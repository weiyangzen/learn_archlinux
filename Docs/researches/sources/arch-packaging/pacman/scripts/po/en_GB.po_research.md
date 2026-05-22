# Research: `sources/arch-packaging/pacman/scripts/po/en_GB.po`

## Purpose
English (United Kingdom) gettext catalog for pacman scripts. It serves as a near-source-language locale with UK spelling/style adjustments where applicable.

## Important symbols and config
- File type/encoding: gettext `.po`; reported as ASCII text by `file` (content-compatible UTF-8).
- Header metadata:
  - `Project-Id-Version: Arch Linux Pacman package manager`
  - `POT-Creation-Date: 2025-11-01 20:25+1000`
  - `Language: en_GB`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Format-sensitive entries: `#, sh-printf-format` count is 202.
- Entry stats:
  - `msgid`: 378
  - `msgstr`: 380
  - `msgid_plural`: 2
  - `msgfmt --statistics`: 376 translated, 1 untranslated, 0 fuzzy

## Dependencies
- Standard gettext catalog consumed in pacman script localization flow.
- Source references map to the same shell scripts as other locales.
- Maintained by pacman contributors (header shows Allan McRae updates through 2025).

## Integration role
- Acts as high-completeness locale baseline for script output with selective UK wording differences (e.g., `colour`, `minimise`).
- Top integration points:
  - `scripts/makepkg.sh.in` (119 refs)
  - `scripts/pacman-key.sh.in` (77 refs)
  - `scripts/repo-add.sh.in` (63 refs)
- Useful as a review comparator for other locales because most strings are filled and close to upstream semantics.

## Risks
- 1 untranslated message remains in lint path:
  - `Overriden %s in package_%s() contains value not in global directive: '%s'`
- Most strings mirror `msgid`; accidental assumption that this file is “identity-only” can hide intentional UK variants.
- Like other locales, many `sh-printf-format` entries mean placeholder integrity must be preserved.

## Study notes
- This catalog is effectively complete and actively maintained.
- Because it is nearly full and semantically close to upstream English, it is a strong reference file for cross-locale diff-based QA.
- The remaining untranslated lint string is low volume but relevant for packaging diagnostics consistency.
