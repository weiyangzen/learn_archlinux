# Research: sources/arch-packaging/devtools/src/checkpkg.in

## Purpose
Compares locally built package artifacts against prior repository versions, focusing on file list differences and SONAME changes.

## Important Symbols / Config
- Options: `--rmdir`, `--warn`, `--makepkg-config`.
- Loads makepkg config + user overrides to resolve `PKGDEST` and architecture behavior.
- For each split package:
  - Finds local package (`find_cached_package`).
  - Resolves comparison package (explicit URL/path/pkgname or `pacman -Spdd`).
  - Produces `filelist-*` and `libraries-*` files in temp dir.
  - Uses `find-libprovides` for SONAME list comparison (`sdiff`).

## Dependencies
`lib/common.sh`, `pacman`, `curl`, `bsdtar`, `diff`, `sdiff`, `find-libprovides`.

## Integration Role
Post-build QA check, also invoked by `makechrootpkg -C` for regression screening before release.

## Risks
- Network/download dependency for previous package if not locally available.
- File list diffs can be noisy for expected package content churn.

## Study Notes
The most decision-relevant output is SONAME delta (`libraries-*`), not raw tar member diff.
