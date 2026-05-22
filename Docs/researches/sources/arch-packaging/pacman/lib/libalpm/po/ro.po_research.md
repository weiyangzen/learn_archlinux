# Research: sources/arch-packaging/pacman/lib/libalpm/po/ro.po

## Purpose
Romanian (`ro`) gettext catalog for localized libalpm logs, warnings, and errors.

## Important Symbols / Config
- File type: GNU gettext `.po` (UTF-8), 1261 lines, 35061 bytes.
- Header highlights:
  - `Language: ro`
  - `Plural-Forms: nplurals=3; plural=(n==1?0:(((n%100>19)||((n%100==0)&&(n!=0)))?2:1));`
  - `POT-Creation-Date: 2025-11-01 17:34+1000`
- Full-file metrics:
  - `entries=235`
  - `c-format flags=234`
  - `fuzzy=0`
  - `empty msgstr entries=47`
- Message refs spread across complete libalpm functional surface, with heavy concentration in `error.c`.

## Dependencies
- gettext extraction and compile flow.
- Runtime locale selection and gettext resolution in libalpm consumers.

## Integration Role
- Romanian language support for backend package management interactions.
- Shared build/integration path with sibling `.po` catalogs.

## Risks
- 47 untranslated entries create large fallback-English footprint.
- Missing entries include unknown-key database parsing and download-user/temporary directory errors, which may surface during incident troubleshooting.

## Study Notes
- Similar completeness profile to `pl.po` (both comparatively underfilled in this set).
- No fuzzy entries; backlog is explicit empty translations rather than uncertain edits.
