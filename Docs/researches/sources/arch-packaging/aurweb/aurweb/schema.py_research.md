# Research: `sources/arch-packaging/aurweb/aurweb/schema.py`

## Purpose
Declarative SQLAlchemy schema definition for aurweb database tables, indexes, and backend-specific type compilation behavior.

## Important Symbols / Config
- `metadata = MetaData()` and many `Table(...)` declarations for core domain entities.
- Backend-aware type compilation:
- `@compiles(TINYINT, "sqlite") -> INTEGER`
- `@compiles(BIGINT, "sqlite") -> INTEGER`
- `db_backend = config.get("database", "backend")` influences conditional types for some numeric columns.
- Major tables include:
- identity/auth: `AccountTypes`, `Users`, `SSHPubKeys`, `Sessions`, `Bans`
- packaging: `PackageBases`, `Packages`, `PackageDepends`, `PackageRelations`, `PackageSources`, `PackageKeywords`, `PackageLicenses`, `PackageGroups`, `PackageComaintainers`, `OfficialProviders`
- workflow/social: `PackageVotes`, `PackageComments`, `PackageNotifications`, `PackageRequests`, `RequestTypes`, `Terms`, `AcceptedTerms`, `VoteInfo`, `Votes`
- infra/policy: `ApiRateLimit`, `PackageBlacklist`
- Numerous indexes and FK `ondelete` policies codify data integrity and query performance assumptions.

## Dependencies
- SQLAlchemy core + MySQL dialect types.
- Internal config for backend mode.

## Integration Role
Authoritative DB contract for initialization (`initdb.py`), ORM model mapping, query planners, and migrations. It is the structural foundation for nearly every runtime feature.

## Risks
- Schema changes require synchronized Alembic migration updates (explicit warning in module docstring).
- Backend-conditional types and retained sqlite compatibility can introduce subtle differences between test and production behavior.
- FK `ondelete` semantics materially affect business behavior (orphaning vs cascading deletion).

## Study Notes
Read alongside ORM model definitions and migration history to understand effective constraints and historical drift.
