# Research: sources/arch-packaging/aurweb/doc/specs/popularity.md

## Purpose
Defines the git-archive documentation entry for popularity data storage, including the config key for locating its git repository.

## Important Symbols / Config
- Section: `[git-archive]`
- Key: `popularity-repo` (path to popularity git repository)
- Linked topical doc: `doc/repos/popularity-repo.md`

## Dependencies
- Depends on aurweb’s git-archive configuration section.
- Depends on the linked `doc/repos/popularity-repo.md` for repository-level details.

## Integration Role
Functions as a configuration reference bridge: it maps operator configuration to the popularity archive repository used by aurweb data flows.

## Risks
- Lacks details on data lifecycle, sync triggers, or expected repo layout.
- If key naming changes in code without doc updates, this page can silently mislead deployments.

## Study Notes
- Best read as a catalog pointer; practical implementation semantics likely live in code/config examples and linked repo docs.
