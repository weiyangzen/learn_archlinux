# Research: sources/arch-packaging/devtools/src/lib/util/pacman.sh

## Purpose
Provides repository metadata helpers backed by a local pacman DB cache for deriving repo/package relationships from PKGBUILD and pkgbase inputs.

## Important Symbols / Config
- `DEVTOOLS_INCLUDE_UTIL_PACMAN_SH`: include guard.
- Readonly paths:
  - `_DEVTOOLS_PACMAN_CACHE_DIR`: cache location (`$XDG_CACHE_DIR` or `$HOME/.cache`).
  - `_DEVTOOLS_PACMAN_CONF_DIR`, `_DEVTOOLS_MAKEPKG_CONF_DIR`: config roots under devtools data dir.
- `update_pacman_repo_cache(repo=multilib)`: lock-protected `pacman -Sy` against chosen repo config.
- `get_pacman_repo_from_pkgbuild(path=PKGBUILD, repo=multilib)`: sources PKGBUILD for `pkgname`, queries pacman `--print-format '%n %r'`, returns first repo.
- `get_pkgnames_from_repo_pkgbase(repo, pkgbases...)`: uses `expac` against `universe.conf` (with runtime DBPath rewrite) to map repo/pkgbase to package names.

## Dependencies
- Internal: `lib/common.sh` for `msg`, `die`, `lock`, `slock`, `lock_close`.
- External binaries: `fakeroot`, `pacman`, `expac`, `sed`, `awk`, `sort`, `realpath`.
- PKGBUILD evaluation via shell `source`.

## Integration Role
Centralizes local metadata querying for other devtools operations that need repository context without repeatedly hitting remote infrastructure.

## Risks
- Sourcing arbitrary PKGBUILD executes shell code; unsafe for untrusted inputs.
- Mixed defaults (`multilib` vs forced `universe` in one path) may produce surprising behavior across repos.
- Cache correctness depends on lock discipline and explicit refresh policy.
- Pacman output parsing with `awk` is format-sensitive.

## Study Notes
- `--nodeps` passed twice to pacman is intentional optimization to skip dependency checks entirely.
- Uses local DB cache as a performance and reproducibility compromise versus always-live repo queries.
