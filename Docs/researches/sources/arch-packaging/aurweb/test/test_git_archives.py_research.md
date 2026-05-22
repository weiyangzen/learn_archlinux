# Research: sources/arch-packaging/aurweb/test/test_git_archives.py

## Purpose
Integration tests for git-archive export script behavior, including metadata/users/pkgbase/pkgname archive repos and commit generation on data changes.

## Important Symbols / Config
- Fixture family patches `aurweb.config.get` for archive repo paths:
  - `mock_metadata_archive`, `mock_users_archive`, `mock_pkgbases_archive`, `mock_pkgnames_archive`.
- Data fixtures: `user`, `package`, and `client`.
- Utility: `commit_count(repo)` walks commit graph length.
- Validates:
  - abstract base contract (`SpecBase` NotImplemented behavior)
  - `GitInfo` config loading
  - first export commit creation
  - metadata change/delete triggers additional commits
  - users/pkgbases/pkgnames archives initialized with commits

## Dependencies
- `pygit2`, FastAPI `TestClient`, pytest, mocks.
- Modules: `aurweb.scripts.git_archive`, archive spec types.
- Models: `User`, `PackageBase`, `Package`.

## Integration Role
Ensures archive mirror outputs stay synchronized with DB state and produce meaningful git history deltas.

## Risks
- Git backend differences or pygit2 version changes may affect commit traversal assumptions.

## Study Notes
- Tests both idempotent and mutation-triggered paths, which is key for scheduled archive jobs.
