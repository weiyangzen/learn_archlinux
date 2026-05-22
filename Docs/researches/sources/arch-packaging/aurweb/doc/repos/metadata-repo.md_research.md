# Research: sources/arch-packaging/aurweb/doc/repos/metadata-repo.md

## Purpose
Defines the `metadata-repo` export format for AUR package metadata, split into `pkgbase.json` (package base attributes) and `pkgname.json` (package-level attributes), optimized for stable Git-diffable archival rather than raw RPC output shape.

## Important Symbols / Config
- Repository artifacts: `pkgbase.json`, `pkgname.json`.
- Field migration contract:
  - Moved from package records to base records: `ID`, `NumVotes`, `Popularity`, plus base metadata (`Keywords`, `FirstSubmitted`, `LastModified`, `OutOfDate`, `Maintainer`, `URLPath`, `PopularityUpdated`).
- Popularity decay formula (client-required):
  - `D = (T - PU) / 86400`
  - `P = Popularity * (0.98^D)`
  - `T`: current UTC seconds, `PU`: `PopularityUpdated` timestamp.
- Optional array fields in `pkgname.json` are present conditionally (`Depends`, `CheckDepends`, `Conflicts`, `Groups`, `MakeDepends`, `OptDepends`, `Provides`, `Replaces`).

## Dependencies
- Conceptually coupled to AUR RPC `type=info` schema and server-side popularity update process.
- Requires client implementations to do time-based popularity recomputation for freshness.

## Integration Role
Serves as the canonical documentation for consumers building indexers, mirrors, or analytics pipelines from AUR archival repos. It clarifies normalization boundaries between package base and package name records and avoids ambiguity in downstream parsers.

## Risks
- Clients that treat stored `Popularity` as current (without decay) will produce stale rankings.
- Conditional keys in `pkgname.json` can break strict-schema parsers if optionality is not modeled.
- Timestamp precision/units assumptions (`seconds`) are critical; mistakes skew popularity heavily.

## Study Notes
- Treat `pkgbase.json` as authoritative for vote/popularity/base metadata.
- Build parser logic that tolerates sparse package objects.
- If building reproducible analytics, persist raw `Popularity` + `PopularityUpdated` and recompute at query time.
