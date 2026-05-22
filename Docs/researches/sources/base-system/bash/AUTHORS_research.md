# Research: sources/base-system/bash/AUTHORS

## Purpose
Master authorship manifest mapping Bash distribution files to original/major contributors for attribution and provenance.

## Important Symbols / Config
- Header rules:
  - Files not listed are stated as created by Chet Ramey.
  - `lib/intl` files are noted as taken from GNU gettext.
- Format: `Filename <tab> authors (first listed = original author)`.
- High-frequency contributor identities include Brian Fox and Chet Ramey; numerous third-party contributors are recorded for specific modules.

## Dependencies
- Depends on stable file naming across the source tree.
- Complements legal context in `COPYING` (license) by documenting copyright authorship lineage.

## Integration Role
- Provenance ledger for core, builtins, libs, examples, docs, and tests.
- Useful for archaeology, patch attribution, and determining ownership context for subsystem changes.

## Risks
- Snapshot-style manifest can drift from actual tree if new files are added without updates.
- Historical names/paths may reference files reorganized in newer versions.
- Not machine-normalized; tooling must parse human-formatted text carefully.

## Study Notes
- Valuable when tracing responsibility for legacy behavior.
- The breadth of listed files highlights Bash as a long-lived multi-contributor codebase with imported components.
