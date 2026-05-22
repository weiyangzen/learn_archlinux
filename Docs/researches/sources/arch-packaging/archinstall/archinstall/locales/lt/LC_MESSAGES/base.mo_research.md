# Research: sources/arch-packaging/archinstall/archinstall/locales/lt/LC_MESSAGES/base.mo

## Purpose
Compiled Lithuanian (`lt`) GNU gettext message catalog for `archinstall` base strings. This binary is the runtime artifact consumed by gettext at execution time for localized CLI/UI text.

## Important Symbols / Config
- File type: GNU message catalog (little endian), revision `0.0`.
- Message count: `86` translated entries present in the compiled catalog.
- Locale scope: `locales/lt/LC_MESSAGES/base.mo` implies domain `base`, locale `lt`, category `LC_MESSAGES`.
- Embedded project hint indicates origin from `archinstall` issue/report strings.

## Dependencies
- Produced from a PO source (peer file: `base.po`) via gettext tooling (typically `msgfmt`).
- Loaded through Python gettext/localization flow in `archinstall` (domain-bound translation lookups).
- Depends on stable msgid keys from upstream source code; key drift invalidates mappings.

## Integration Role
- Final runtime localization asset shipped in packaging tree.
- Enables Lithuanian output without parsing PO text at runtime.
- Serves packaging/distribution stage rather than authoring stage.

## Risks
- Catalog appears to contain far fewer entries than PO source, indicating potential staleness or partial compile coverage.
- Binary format is not human-reviewable; semantic validation must happen against PO and runtime checks.
- If PO updates are not recompiled, users receive outdated/unfinished translations.

## Study Notes
- Provenance: sibling `base.po` exists in same directory and is authoritative editable source.
- Binary metadata confirms this is not corrupted plain data; it is valid gettext MO.
- Recommended validation path: compare `msgfmt --statistics` output from current PO against this MO during packaging CI.
