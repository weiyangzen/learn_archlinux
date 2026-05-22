# Research: sources/arch-packaging/aurweb/aurweb/testing/alpm.py

## Purpose
Implements `AlpmDatabase`, a fake libalpm repository/database manager for tests. It creates package metadata directories and compiles a `test.db` archive to simulate repository state.

## Important Symbols / Config
- `AlpmDatabase.repo = "test"`: fixed repository namespace.
- `__init__(database_root)`: creates `local/` and `remote/` roots.
- `_get_pkgdir(pkgname, pkgver, repo)`: creates package version directory (`pkgname-pkgver-1`).
- `add(pkgname, pkgver, arch, provides=[])`: renders package `desc` from Jinja template.
- `remove(pkgname)`: regex-deletes matching package dirs from repo.
- `compile()`: builds `../test.db` via `bsdtar -czvf ../test.db *` and logs md5.

## Dependencies
- Python stdlib: `os`, `re`, `shutil`, `subprocess`, `hashlib`.
- `aurweb.templates.base_template`: loads `testing/alpm_package.j2`.
- `aurweb.util.file_hash`: hash calculation for debug logging.
- External tool requirement: `bsdtar` available in PATH.

## Integration Role
Supports package dependency/provider resolution tests by creating a predictable, local fake package repository layout and database archive.

## Risks
- `provides` default is mutable list (`[]`), which can cause shared-state bugs if mutated.
- `compile()` uses shell wildcard through `bash -c`; behavior depends on shell/tooling availability.
- `remove()` regex assumes numeric-dot versions only (`[0-9.]+`), may miss nonstandard test versions.
- Assertions on subprocess return code provide hard failure but limited diagnostics.

## Study Notes
- Recompile is triggered after every add/remove, keeping `test.db` always synchronized.
- Database file is a tar archive, not a full pacman DB engine; this is sufficient for many parser-side tests.
- Logging of file list/regex/delete targets helps diagnose fixture drift.
