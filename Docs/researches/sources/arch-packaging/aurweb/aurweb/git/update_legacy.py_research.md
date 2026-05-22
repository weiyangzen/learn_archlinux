# Research: sources/arch-packaging/aurweb/aurweb/git/update_legacy.py

## Purpose
Legacy Git update hook using `srcinfo` parser utilities instead of `alpm`. It provides equivalent policy enforcement and DB metadata refresh behavior for deployments that have not switched to the newer parser path.

## Important symbols/config
- Module config:
- `serve.repo-path`, `serve.repo-regex`
- Constant: `allowed_license_file_exts = ("md", "txt")`
- Parsing helpers:
- `extract_arch_fields(pkginfo, field)`
- `parse_dep(depstring)`
- Metadata lifecycle:
- `validate_metadata(metadata, commit)`
- `save_metadata(metadata, conn, user)`
- Control flow: `main()` for push/restore processing

## Dependencies
- Internal: `aurweb.config`, `aurweb.db`, shared helpers from `aurweb.git.update_common`.
- Parsing stack: `srcinfo.parse`, `srcinfo.utils`.
- Git: `pygit2`.
- OS files: SPDX identifier/exception lists in `/usr/share/licenses/...`.

## Integration role
- Selected by `update.py` when `update.alpm-parser` is false.
- Consumes the same env and CLI update-hook contract as the new implementation.
- Performs the same branch/ref updates and notification behavior to keep surrounding systems consistent.

## Risks
- Depends on host-provided SPDX lists at fixed absolute paths; missing files break push validation.
- Legacy parser semantics can diverge from `alpm` behavior, causing inconsistent acceptance/rejection across deployments.
- Manual dependency parsing (`parse_dep`) is simpler and may be less expressive for edge-case relation strings.

## Study notes
- LICENSES policy differs from new hook: checks filename extensions and SPDX-like basenames, rather than calling `pkgctl license check`.
- Includes explicit parse error reporting with line numbers from `srcinfo.parse`.
- Preserves non-fast-forward protection, blacklist/provider checks, and package overwrite prevention consistent with modern hook flow.
