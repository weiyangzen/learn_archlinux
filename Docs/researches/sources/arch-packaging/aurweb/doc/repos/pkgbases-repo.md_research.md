# Research: sources/arch-packaging/aurweb/doc/repos/pkgbases-repo.md

## Purpose
Documents `pkgbases-repo`, a minimal repository containing only a flat list of package base names in `pkgbase.json`.

## Important Symbols / Config
- Artifact: `pkgbase.json`.
- Data shape: JSON array of strings (each string is one package base identifier).

## Dependencies
- Depends on upstream AUR package base namespace consistency.
- Typically consumed alongside richer repos (`metadata-repo`) for lookup expansion.

## Integration Role
Acts as a lightweight enumeration index for package bases, useful for fast existence checks, iteration seeds, or synchronization cursors before loading detailed metadata.

## Risks
- No embedded metadata (timestamps, owners, versions), so consumers must join with other repos for semantics.
- Any assumption that entries are sorted/deduplicated should be validated by consumer logic rather than inferred.

## Study Notes
- Use this file as an index primitive, not as a source of package attributes.
- Pair with `metadata-repo/pkgbase.json` when resolving base-level details.
