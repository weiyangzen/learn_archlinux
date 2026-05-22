# Research: sources/arch-packaging/aurweb/aurweb/archives/spec/pkgnames.py

## Purpose
Exports sorted package names into a JSON list for archive/index use cases.

## Important Symbols / Config
- `ORJSON_OPTS` for deterministic formatting.
- `Spec.__init__()` reads `git-archive.pkgnames-repo`.
- `Spec.generate()` queries `Package.Name`, joins `PackageBase` on base ID, orders ascending, and writes `pkgname.json`.

## Dependencies
- External: `orjson`.
- Internal: `aurweb.config`, `aurweb.db`, models (`Package`, `PackageBase`), `.base` abstractions.

## Integration Role
- Provides canonical package-name index data without full metadata payload.
- Join with `PackageBase` enforces relation presence while selecting names.

## Risks
- Full dataset loaded with `.all()`.
- No explicit deduplication in query; relies on upstream data integrity.

## Study Notes
- Mirrors structure of sibling list-export specs to keep maintenance predictable.
