# Research: sources/arch-packaging/aurweb/doc/git-archive.md

## Purpose
Specification overview for aurweb-generated archive Git repositories created by `aurweb/scripts/git_archive.py`, including fetch/update workflow and spec module model.

## Important Symbols / Config
- Warning: implementation is experimental.
- Config section `[git-archive]`:
- `author`
- `author-email`
- Update workflow:
- Initial clone: `git clone --depth=1 ... archive.git`
- Incremental update: `git pull`
- Space maintenance: `git gc --aggressive`
- Spec module namespace: `aurweb.archives.spec.<name>`.
- Official specs listed:
- `metadata`, `users`, `pkgbases`, `pkgnames`.

## Dependencies
- Git CLI and storage behavior (`clone`, `pull`, `gc`).
- aurweb archive script implementation and spec modules.
- Related spec/repo docs under `doc/specs/` and `repos/`.

## Integration Role
- Documents machine-consumable archival outputs that complement or replace legacy flat package list generation.
- Serves operators consuming AUR metadata snapshots and maintainers extending archive specs.

## Risks
- Experimental status implies schema/history guarantees are weak.
- Aggressive GC guidance is useful operationally but can complicate forensic recovery expectations if misunderstood.
- Consumers tightly coupling to one spec’s format may break when specs evolve.

## Study Notes
- The design emphasizes composable “spec modules,” suggesting archive outputs are intended to be extensible by domain (users/package names/package bases/metadata).
