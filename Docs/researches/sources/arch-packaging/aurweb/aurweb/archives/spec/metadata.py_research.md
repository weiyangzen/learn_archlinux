# Research: sources/arch-packaging/aurweb/aurweb/archives/spec/metadata.py

## Purpose
Builds rich package metadata archives by querying AUR package records and emitting JSON maps keyed by package name and package base.

## Important Symbols / Config
- `ORJSON_OPTS = orjson.OPT_SORT_KEYS | orjson.OPT_INDENT_2` for deterministic, human-readable JSON.
- `Spec.__init__()` reads repo path from config key: `git-archive.metadata-repo`.
- `Spec.generate()`:
- Builds base SQLAlchemy query joining `Package`, `PackageBase`, and optional `User` maintainer.
- Uses `RPC(version=5, type="info")` to materialize RPC-shaped metadata.
- Executes `rpc.subquery({pkg.ID for pkg in packages})` for extra package detail hydration.
- Produces two payloads:
- `pkgname.json`: dict `{pkgname: package_info}`
- `pkgbase.json`: dict `{pkgbase: pkgbase_info}`
- Explicitly strips/reshapes keys (`PackageBaseID`, `URLPath`, timestamps, maintainer/meta fields, `ID`).
- Adds `PopularityUpdated` from ORM timestamp (`package.PopularityUpdated.timestamp()`).

## Dependencies
- External libs: `orjson`.
- Internal modules: `aurweb.config`, `aurweb.db`, models (`Package`, `PackageBase`, `User`), `aurweb.rpc.RPC`.
- Inherits common output API from `.base` (`GitInfo`, `SpecBase`, `SpecOutput`).

## Integration Role
- Feeds a metadata git repository with canonical JSON snapshots used by downstream tooling/search/index consumers.
- Aligns output schema with AUR RPC `type=info` representation while tailoring high-churn fields.

## Risks
- `print(...)` calls introduce side-effect logging; noisy in daemonized contexts.
- If `PopularityUpdated` is null/unset for any package, `.timestamp()` may raise.
- `pkgbases[pkgbase_name] = ...` means last package encountered per base wins, relying on same-base metadata consistency.
- Comment says NumVotes/Popularity removal is disabled (code commented out), so churn-control intent is not currently enforced.

## Study Notes
- Module prioritizes deterministic JSON output and normalized key ordering for git diff stability.
- Uses RPC layer instead of direct ORM serialization to preserve client-facing field semantics.
