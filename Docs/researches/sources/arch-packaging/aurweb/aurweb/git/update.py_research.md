# Research: sources/arch-packaging/aurweb/aurweb/git/update.py

## Purpose
Primary Git update hook implementation using modern `alpm` `.SRCINFO` parsing. It validates incoming commits, enforces packaging/repository policy, writes package metadata to DB, updates helper refs, and triggers update notifications.

## Important symbols/config
- Module config:
- `serve.repo-path`
- `update.alpm-parser`
- Runtime license-check config reads: `options.license_check_timeout`, `options.pkgctl_executable`
- Relation helpers:
- `sql_rel_name`, `sql_rel_description`, `sql_rel_requirement`, `sql_architecture`
- Metadata lifecycle:
- `validate_metadata(metadata, commit)`
- `save_metadata(metadata, conn, user)`
- `temporary_checkout(repo, commit)` for filesystem-based license checks
- Control flow:
- `main()` handles push/restore mode, validation, DB updates, refs, notifications
- `cli_main()` toggles to legacy hook if `update.alpm-parser` is disabled

## Dependencies
- Internal: `aurweb.config`, `aurweb.db`, `aurweb.git.update_common`.
- Parsing/model stack: `alpm.alpm_srcinfo`, `alpm.alpm_types`, `alpm.type_aliases`.
- Git: `pygit2`.
- System tools: configured `pkgctl` for REUSE license compliance checks.

## Integration role
- Executed by Git receive/update pipeline configured in `serve.py`.
- Uses env contract from SSH flow: `AUR_USER`, `AUR_PKGBASE`, `AUR_PRIVILEGED`, optional `AUR_OVERWRITE`.
- Writes to many package-related tables (`Packages`, dependency/relation/source/license/group mapping tables, notifications).
- Maintains branch/ref plumbing (`refs/heads/<pkgbase>`, `refs/namespaces/<pkgbase>/HEAD`).

## Risks
- High coupling to DB schema and `alpm` object model; schema/parser changes can break insert paths.
- License check executes external process per commit containing `LICENSES`; timeout/tool misconfig can block pushes.
- Non-fast-forward detection is bypassable for privileged users with overwrite flag; operational safeguards depend on role hygiene.
- Validation is strict on repository shape; false positives can interrupt contributor workflow if rules evolve.

## Study notes
- Enforces root-level repository structure with only optional `keys/pgp/*.asc` and `LICENSES/*` subtrees.
- Rejects oversized blobs via shared `validate_blob_size` and emits warning when `.SRCINFO` is unchanged.
- `save_metadata` clears previous package-derived rows and repopulates from parsed merged package state, including arch-specific dependencies/relations.
