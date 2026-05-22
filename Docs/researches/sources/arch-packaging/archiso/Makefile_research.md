# Research: sources/arch-packaging/archiso/Makefile

## Purpose
Build/install automation for archiso scripts, profiles, documentation, and manpage generation.

## Important Symbols/Config
- Install path variables: `PREFIX`, `BIN_DIR`, `DOC_DIR`, `MAN_DIR`, `PROFILE_DIR` (with `DESTDIR` support).
- `DOC_FILES`: `docs/*` and `*.rst`.
- `SCRIPT_FILES`: shell scripts across `archiso/`, `scripts/`, `.gitlab/ci/`, and profile helper paths.
- `VERSION` derived from `git describe --long --abbrev=7` and transformed by `sed`.
- Targets:
  - `check` -> `shellcheck`
  - `install` -> `install-scripts install-profiles install-doc install-man`
  - `install-man` writes `man/version.rst` and runs `rst2man`.

## Dependencies
- Runtime tools: `install`, `cp`, `git`, `sed`, `shellcheck`, `rst2man`.
- Presence of docs/man/profile directories and scripts.

## Integration Role
Central local/packaging entrypoint for linting and staged installation into system paths.

## Risks
- `VERSION` calculation depends on git metadata/tags; shallow or detached exports may yield degraded versioning.
- `DOC_FILES=$(wildcard docs/*)` can unintentionally include non-doc artifacts if directory contents expand.

## Study Notes
`CONTRIBUTING.rst` references `make lint`, but this file uses `make check`; reconcile during contributor workflow cleanup.
