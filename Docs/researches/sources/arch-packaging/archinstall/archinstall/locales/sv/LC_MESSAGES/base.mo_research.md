# Research: sources/arch-packaging/archinstall/archinstall/locales/sv/LC_MESSAGES/base.mo

## Purpose
Compiled GNU gettext catalog for Swedish (`sv`) translations used by `archinstall` runtime. This binary is what the installer loads during execution for localized UI strings.

## Metadata / Provenance
- Source path: `sources/arch-packaging/archinstall/archinstall/locales/sv/LC_MESSAGES/base.mo`
- File size: `55,874` bytes
- File type (`file`): GNU message catalog (little endian), revision `0.0`, `558` messages
- SHA-256: `dcae5366d7a58cc9807035df0c90d734cb9b8afa1bc497cf786faef4b1126c0d`
- Binary header sample (`xxd -l 64`): starts with `de12 0495`, matching gettext MO magic in little-endian form.

## Important Symbols / Config
- Message table count embedded in header: `558` entries.
- Locale path convention: `locales/sv/LC_MESSAGES/base.mo` (domain-like basename `base`).
- Plural behavior and metadata are baked into binary from PO header.

## Dependencies
- Generated from the sibling text catalog (`base.po`) via gettext tooling (typically `msgfmt`).
- Consumed by Python gettext/i18n loading path in `archinstall` (domain/catalog resolution by locale).

## Integration Role
- Production-ready localization artifact for Swedish installer sessions.
- Acts as the runtime counterpart of editable translation sources.
- Co-located with `base.po` to support source/binary translation lifecycle in packaging workflows.

## Risks
- Binary drift risk: `base.mo` can become stale if `base.po` is updated without recompilation.
- Placeholder integrity is not human-readable here; format-string errors may only surface at runtime unless validated at build time.
- Merge conflicts are hard to review due to binary format.

## Study Notes
- Treat `.mo` as build output; edits should be performed in `.po` and recompiled.
- For provenance checks, retain hash + size in audits.
- For regression checks, compare message count and re-run gettext format validation in CI.
