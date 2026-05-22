# Research: sources/arch-packaging/aurweb/doc/repos/pkgnames-repo.md

## Purpose
Documents `pkgnames-repo`, a minimal repository exposing package names as a flat JSON array in `pkgname.json`.

## Important Symbols / Config
- Artifact: `pkgname.json`.
- Data shape: JSON array of package-name strings.

## Dependencies
- Bound to AUR package naming corpus and update cadence.
- Commonly paired with metadata sources to resolve package attributes.

## Integration Role
Provides a compact package-name index for discovery, validation, and traversal workloads where full package objects are unnecessary at first pass.

## Risks
- Contains only names; consumers needing versioning/dependencies/maintainers must join against `metadata-repo`.
- Consumers should not hardcode ordering or uniqueness guarantees unless verified during ingest.

## Study Notes
- Good first-stage input for batch RPC or metadata fetch strategies.
- Keep deduplication and normalization in consumer pipeline, not assumed from this contract alone.
