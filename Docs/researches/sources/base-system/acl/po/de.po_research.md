# Research: sources/base-system/acl/po/de.po

## Purpose
German (`de`) translation catalog for ACL user-facing messages from `libacl` and tools (`chacl`, `setfacl`, `getfacl`, `do_set`).

## Important Symbols / Config
- Header: `Project-Id-Version: acl-2.1.2`, `POT-Creation-Date: 2021-03-02`, `PO-Revision-Date: 2003-01-23`, `charset=UTF-8`.
- Contains translated diagnostics/help text for core ACL command options and runtime errors.
- No `#, fuzzy` markers detected.

## Dependencies
- Bound to msgids extracted from C sources under `libacl/` and `tools/`.
- Built through gettext pipeline defined by `LINGUAS` + `Makevars`.

## Integration Role
Provides German CLI UX for ACL operations and error handling, reducing dependence on English-only diagnostics.

## Risks
- Very old revision date relative to POT date suggests translation staleness risk.
- Header-only `msgstr ""` entries are expected, but unchecked msgid drift can still yield subtle untranslated fragments.

## Study Notes
Coverage appears broad for major command help and error strings; age is the main quality concern, not obvious fuzzy-state debt.
