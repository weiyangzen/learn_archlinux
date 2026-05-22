# Research: sources/arch-packaging/archinstall/archinstall/locales/hi/LC_MESSAGES/base.mo

## Purpose
Compiled Hindi gettext catalog for Archinstall UI/runtime messages. This binary is loaded at runtime for `hi` locale and is generated from the sibling `base.po` source.

## File Metadata / Provenance
- Path: `sources/arch-packaging/archinstall/archinstall/locales/hi/LC_MESSAGES/base.mo`
- Size: `101574` bytes
- Type: GNU gettext message catalog (.mo), little-endian
- Surrounding locale context: sibling files in `.../hi/LC_MESSAGES/` are `base.po` and this `base.mo`

## Important Symbols / Structure
- GNU MO magic: `0x950412de` (little-endian expected `0x950412de`)
- Revision field: `0` (GNU revision 0 format)
- Declared message count: `675`
- Original string table offset: `28`
- Translation string table offset: `5428`

## Dependencies
- Consumed by Python gettext/internationalization flow in Archinstall runtime.
- Built from `base.po` via gettext tooling (`msgfmt`) during localization packaging/update workflows.

## Integration Role
- Provides fast lookup of translated strings for interactive installer prompts, warnings, and configuration labels.
- Must stay synchronized with upstream message IDs used by Archinstall code paths.

## Risks
- Binary is not human-reviewable; drift or stale translations are hard to detect without PO/source diffing.
- Placeholder mismatch risk (`{}`, `{name}`) only surfaces at runtime if PO/MSGFMT checks are bypassed.
- Corruption or wrong endianness/header would break locale loading silently or fall back to default language.

## Study Notes
- Treat `.mo` as build artifact; primary audit/edit surface is `base.po`.
- For future verification: regenerate `.mo` from `.po` and compare message count/hash to detect stale artifacts.
