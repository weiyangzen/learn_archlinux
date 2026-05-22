# Research: sources/arch-packaging/aurweb/aurweb/archives/spec/pkgbases.py

## Purpose
Exports a sorted list of package base names as a JSON artifact.

## Important Symbols / Config
- `ORJSON_OPTS` enables sorted, indented JSON.
- `Spec.__init__()` reads `git-archive.pkgbases-repo`.
- `Spec.generate()` queries `PackageBase.Name` ordered ascending and writes `pkgbase.json`.

## Dependencies
- External: `orjson`.
- Internal: `aurweb.config`, `aurweb.db`, `aurweb.models.PackageBase`, `.base` classes.

## Integration Role
- Supplies a lightweight index repository for consumers that only need package base identifiers.

## Risks
- Uses `.all()` and list materialization; memory scales with row count.
- No explicit null handling for names.

## Study Notes
- Part of a consistent pattern of narrow index specs alongside `pkgnames.py` and `users.py`.
