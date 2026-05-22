# Research: sources/arch-packaging/aurweb/doc/specs/users.md

## Purpose
Specifies the git-archive config key for the users archive repository in aurweb documentation.

## Important Symbols / Config
- Section: `[git-archive]`
- Key: `users-repo` (path to users git repository)
- Linked topical doc: `doc/repos/users-repo.md`

## Dependencies
- Depends on aurweb reading `[git-archive]` settings.
- Depends on `doc/repos/users-repo.md` for repository-specific behavior and context.

## Integration Role
Represents the user-data archive repository mapping within the broader aurweb git-archive spec set.

## Risks
- Extremely concise content may hide assumptions about repository permissions and integrity requirements.
- Documentation coupling via relative link means directory refactors can break discoverability.

## Study Notes
- Conforms to the same minimal template as related spec files; useful for quick key lookup, not full implementation understanding.
