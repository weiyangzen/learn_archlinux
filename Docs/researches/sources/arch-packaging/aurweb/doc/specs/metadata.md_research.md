# Research: sources/arch-packaging/aurweb/doc/specs/metadata.md

## Purpose
Defines the git-archive specification entry for AUR package metadata storage, documenting which configuration key points to the metadata git repository.

## Important Symbols / Config
- Section: `[git-archive]`
- Key: `metadata-repo` (filesystem path to metadata git repo)
- Linked topical doc: `doc/repos/metadata-repo.md`

## Dependencies
- Depends on aurweb configuration parsing for `[git-archive]` keys.
- Depends on companion repository documentation under `doc/repos/`.

## Integration Role
Acts as a thin spec node in aurweb docs: it binds one config knob to one archival repository role so operators can wire repository paths correctly.

## Risks
- Minimal detail here can lead to ambiguity (path format, permissions, expected repository structure are not described in this file).
- Broken or moved linked topical doc would reduce operator guidance.

## Study Notes
- This file is intentionally skeletal and serves as an index pointer, not a full behavior spec.
- Should be read together with the linked repository-specific markdown for operational details.
