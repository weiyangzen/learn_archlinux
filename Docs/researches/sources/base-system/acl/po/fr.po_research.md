# Research: sources/base-system/acl/po/fr.po

## Purpose
French (`fr`) translation catalog for ACL message domain, covering library errors and tool usage text.

## Important Symbols / Config
- Header: `Project-Id-Version: acl 2.2.53`, `POT-Creation-Date: 2022-11-16`, `PO-Revision-Date: 2022-11-16`, `charset=UTF-8`.
- Maintainer metadata references Debian French l10n team.
- One `#, fuzzy` block in long `getfacl` options section.

## Dependencies
- Extracted msgids from `libacl/*.c` and `tools/*.c`, compiled via gettext.

## Integration Role
Most up-to-date major locale in this set; likely acts as a high-quality reference translation for recent ACL strings.

## Risks
- Remaining fuzzy long-option block can still degrade correctness/consistency of help output.
- Some line wrapping/alignment artifacts in translated help may affect terminal readability.

## Study Notes
Compared with other locales, metadata freshness is strong. Review and clear the single fuzzy block to move this locale to fully vetted state.
