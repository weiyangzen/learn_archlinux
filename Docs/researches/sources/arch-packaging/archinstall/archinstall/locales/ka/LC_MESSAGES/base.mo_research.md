# Research: `sources/arch-packaging/archinstall/archinstall/locales/ka/LC_MESSAGES/base.mo`

## Purpose
Compiled GNU gettext catalog (`.mo`) for Georgian (`ka`) localization of `archinstall` base UI/CLI strings. This binary is the runtime artifact loaded by gettext when `LANG/LC_MESSAGES` resolves to Georgian.

## Metadata / Provenance
- Source path: `sources/arch-packaging/archinstall/archinstall/locales/ka/LC_MESSAGES/base.mo`
- File size: `69995` bytes
- Detected type: `GNU message catalog (little endian), revision 0.0`
- Catalog cardinality: `390` messages (from binary header / file signature)
- Binary header fields (little-endian GNU MO):
  - magic: `0x950412de`
  - revision: `0.0`
  - number of strings: `390`
  - original table offset: `28`
  - translation table offset: `3148`
  - hash table size/offset: `521` / `6268`

## Important Symbols / Config
- Not source code; no callable symbols.
- Encodes `msgid -> msgstr` lookup table used by gettext at runtime.
- Header fingerprint implies standard GNU gettext toolchain output, expected from `msgfmt` over corresponding `base.po`.

## Dependencies
- Runtime: GNU gettext-compatible lookup behavior in Python/archinstall i18n stack.
- Build-time provenance dependency: companion editable source catalog `base.po` in the same directory.

## Integration Role
- Sits in `archinstall/locales/ka/LC_MESSAGES`, matching locale discovery conventions.
- Enables Georgian text rendering for installer prompts, partitioning dialogs, network configuration, profile flows, and error/help messages.

## Risks
- Binary opacity: direct review of individual translations is not practical without decompilation; quality must be validated against `base.po` and/or runtime tests.
- Drift risk: if `.po` changes without recompiling `.mo`, installed runtime strings may be stale.
- Encoding/display risk remains downstream (font support in TTY/UI), even if catalog lookup succeeds.

## Study Notes
- Catalog type and header shape are valid for GNU gettext.
- Message count in compiled binary (`390`) is lower than total textual entries in current `base.po` (`572`), suggesting source evolution and/or partial compilation state; this should be validated in packaging/build pipeline.
