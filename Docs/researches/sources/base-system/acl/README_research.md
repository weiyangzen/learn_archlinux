# Research: sources/base-system/acl/README

## Purpose
Provides minimal project orientation for ACL package consumers and contributors: upstream home, install documentation location, and conceptual ACL manual reference.

## Important Symbols / Config
- Upstream project URL: `https://savannah.nongnu.org/projects/acl`.
- Build/install guidance pointer: `doc/INSTALL`.
- Functional documentation pointer: `acl(5)` man page.

## Dependencies
- Depends on packaged docs/manpages being available (`doc/INSTALL`, manual set).
- Assumes users have standard man-page tooling for `acl(5)` lookup.

## Integration Role
- Entry-level routing document from repository root to authoritative build and usage docs.
- Keeps root README short while deferring specifics to maintained docs.

## Risks
- Sparse content means readers must follow external/internal references for actionable details.
- If doc paths change, this file becomes stale quickly.

## Study Notes
- Intentionally concise, typical of established Unix packages where manuals are primary documentation.
