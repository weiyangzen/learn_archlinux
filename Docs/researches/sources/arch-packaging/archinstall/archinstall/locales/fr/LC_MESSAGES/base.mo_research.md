# Research: sources/arch-packaging/archinstall/archinstall/locales/fr/LC_MESSAGES/base.mo

## Purpose
Compiled GNU gettext message catalog for Archinstall French locale (`fr`) in runtime-consumable binary form. This file is loaded by gettext at execution time to provide translated UI strings/messages without parsing the `.po` text file.

## File Metadata / Provenance
- Path: `sources/arch-packaging/archinstall/archinstall/locales/fr/LC_MESSAGES/base.mo`
- Type: GNU message catalog (little endian), revision 0
- Size: 55,910 bytes
- mtime: 2026-05-22 11:16:33 (local)
- SHA-256: `c0b7baef7572d325ba8ae43dda5bf8733a33a7a059f3d7cc1e7a247f73d2e129`

## Binary Structure (inspected header)
- Magic: `0x950412de` (little-endian MO)
- Revision: `0`
- Declared string count: `519`
- Original string table offset: `28`
- Translation table offset: `4180`
- Hash table size: `701`
- Hash table offset: `8332`

## Important Symbols / Config Signals
- Domain implied by location/name: `base` (`LC_MESSAGES/base.mo`)
- Locale: `fr`
- Catalog entries include installer prompts, warnings, menu labels, partitioning/network/security messages, and profile/UI help text.

## Dependencies
- Runtime: Python gettext (or equivalent GNU gettext loader) in Archinstall.
- Build dependency: generated from corresponding `base.po` via gettext tooling (`msgfmt`) during localization/release workflow.

## Integration Role
- Participates in i18n lookup chain for Archinstall’s `base` text domain.
- Used at runtime when `fr` locale is selected; integrates with CLI/TUI rendering paths and installation workflow messaging.

## Risks / Quality Notes
- Binary catalogs are hard to diff-review directly; semantic translation regressions are mostly discoverable only by comparing source `.po` or runtime behavior.
- Potential drift risk if `.po` changes are not recompiled into `.mo` during packaging.
- Placeholder/order mismatches (e.g., brace-format tokens) cannot be quickly validated by visual binary inspection.

## Study Notes
- `file` utility reports 519 messages, while the paired `.po` contains more `msgid` entries (including variants/obsolete entries). This discrepancy is expected due to compilation and catalog filtering behavior.
- For actionable linguistic review, use `base.po`; treat this `.mo` as deployment artifact verification (integrity, size, and headers).
