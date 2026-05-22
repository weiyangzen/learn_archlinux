# Research: sources/arch-packaging/devtools/src/diffpkg.in

## Purpose
Flexible package archive comparator for local/repo package versions using content list, `.PKGINFO`, `.BUILDINFO`, or `diffoscope`.

## Important Symbols / Config
- Modes: `--list` (default), `--pkginfo`, `--buildinfo`, `--diffoscope`.
- Output controls: unified/side-by-side, color, width (`auto|columns|NUM`), verbose.
- `fetch_pkg()`: resolves inputs from URL/path/pkgname; pool-first lookup (`/srv/ftp/pool` by default) then pacman DB.
- `tar_list()` normalizes module paths in non-verbose mode.
- `diff_pkgs()` prepares selected extraction artifacts and computes dynamic width when requested.

## Dependencies
`lib/common.sh`, makepkg config files, `pacman`, `curl`, `bsdtar`, `diff`, optional `diffoscope`.

## Integration Role
Manual and scripted forensic diff tool used for package regression analysis and reproducibility debugging.

## Risks
- `--diffoscope` can be resource-heavy.
- Width/mode combinations can affect readability for very large metadata.

## Study Notes
Two invocation models: one/two explicit package targets, or implicit local-PKGBUILD-built package versus latest repo/pool candidate.
