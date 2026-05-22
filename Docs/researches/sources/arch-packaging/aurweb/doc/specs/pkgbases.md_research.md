# Research: sources/arch-packaging/aurweb/doc/specs/pkgbases.md

## Purpose
Defines the git-archive spec entry for package base archival data and identifies the configuration key for its backing git repository.

## Important Symbols / Config
- Section: `[git-archive]`
- Key: `pkgbases-repo` (path to pkgbases git repository)
- Linked topical doc: `doc/repos/pkgbases-repo.md`

## Dependencies
- Depends on aurweb config machinery supporting the `pkgbases-repo` key.
- Depends on `doc/repos/pkgbases-repo.md` for deeper repository semantics.

## Integration Role
Provides doc-level contract between runtime config and the pkgbases archive repository used by aurweb’s archival workflows.

## Risks
- High-level wording only; does not describe validation or failure behavior for invalid paths.
- If downstream docs drift, this pointer page may remain correct syntactically but misleading operationally.

## Study Notes
- Pattern-matched with sibling specs (`metadata`, `pkgnames`, `popularity`, `users`), indicating a standardized one-file-per-repository doc convention.
