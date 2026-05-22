# Research: sources/arch-packaging/aurweb/doc/repos/users-repo.md

## Purpose
Documents `users-repo`, a minimal export where `users.json` stores usernames as a flat array.

## Important Symbols / Config
- Artifact: `users.json`.
- Data shape: JSON array of username strings.

## Dependencies
- Depends on AUR account namespace and publication policy for user listing.
- Often integrated with package-maintainer correlation datasets outside this repo.

## Integration Role
Supplies a lightweight user index for tooling that needs account enumeration, referential validation, or joins against maintainer fields from metadata repositories.

## Risks
- No user attributes (IDs, status, roles) are provided, so enrichment must come from other sources.
- Username casing/normalization assumptions should be handled carefully by consumers.

## Study Notes
- Treat as an index-only dataset.
- Useful as a referential sanity check when processing maintainer-related metadata.
