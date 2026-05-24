# Folder Research: sources/arch-packaging/devtools/src

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 15
- Recursive files: 70
- Direct child folders: 1

## Direct Child Folders

- `sources/arch-packaging/devtools/src/lib`

## Direct File Signals

### `sources/arch-packaging/devtools/src/arch-nspawn.in`

- Status: `OK`
- Wrapper around `systemd-nspawn` for Arch chroots with pacman-aware setup. It injects host mirror/cache/key configuration and executes commands in a validated devtools chroot.
- - `nspawn_args`: core container arguments (`--directory`, `--as-pid2`, machine/slice naming, timezone off).

### `sources/arch-packaging/devtools/src/archbuild.in`

- Status: `OK`
- Build orchestration wrapper that derives target repo/arch from invoked command name (for example `extra-x86_64-build`) and runs `makechrootpkg` with official defaults.
- - Command-name parsing sets `repo`, `arch`, special `multilib` handling.

### `sources/arch-packaging/devtools/src/archrelease.in`

- Status: `OK`
- Legacy release helper (deprecated) for tagging and pushing package releases from canonical packaging repos.
- - Deprecation warning unless `_DEVTOOLS_COMMAND` is set.

### `sources/arch-packaging/devtools/src/checkpkg.in`

- Status: `OK`
- Compares locally built package artifacts against prior repository versions, focusing on file list differences and SONAME changes.
- - Options: `--rmdir`, `--warn`, `--makepkg-config`.

### `sources/arch-packaging/devtools/src/commitpkg.in`

- Status: `OK`
- Legacy end-to-end release automation: validate package metadata/artifacts, commit repo changes, tag release, sign binaries, and upload to staging.
- - `check_pkgbuild_validity()`: rejects insecure source hash-only PKGBUILDs (`cksums`, `md5sums`, `sha1sums`).

### `sources/arch-packaging/devtools/src/diffpkg.in`

- Status: `OK`
- Flexible package archive comparator for local/repo package versions using content list, `.PKGINFO`, `.BUILDINFO`, or `diffoscope`.
- - Modes: `--list` (default), `--pkginfo`, `--buildinfo`, `--diffoscope`.

### `sources/arch-packaging/devtools/src/export-pkgbuild-keys.in`

- Status: `OK`
- Exports `validpgpkeys` declared in `PKGBUILD` into repository-tracked armored key files at `keys/pgp/*.asc`.
- - Reads `validpgpkeys` by sourcing `PKGBUILD` in a subshell/mapfile pipeline.

### `sources/arch-packaging/devtools/src/find-libdeps.in`

- Status: `OK`
- ELF shared-library relationship extractor used in two modes (`find-libdeps` and `find-libprovides`) depending on script name.
- - Mode detection via script basename suffix (`deps` vs `provides`).

### `sources/arch-packaging/devtools/src/finddeps.in`

- Status: `OK`
- Searches an ABS-style source tree for PKGBUILDs depending on a given dependency name.
- - Input: single `depname` positional argument.

### `sources/arch-packaging/devtools/src/lddd.in`

- Status: `OK`
- Legacy host audit script to find ELF binaries with unresolved dynamic library links and suggest packages to rebuild.
- - Scans trees from `$PATH`, common library dirs, and `/etc/ld.so.conf.d/*` content.

### `sources/arch-packaging/devtools/src/makechrootpkg.in`

- Status: `OK`
- Main clean-chroot build engine for Arch packages. It syncs/creates working chroot copies, downloads sources, builds with `makepkg` as non-root, collects artifacts, and optionally runs validation steps.
- - Defaults: `makepkg_args=(--syncdeps --noconfirm --log --holdver --skipinteg)`.

### `sources/arch-packaging/devtools/src/makerepropkg.in`

- Status: `OK`
- Reproducibility validator: rebuilds package(s) in a clean environment reconstructed from reference package `.BUILDINFO`, then compares byte-level artifacts.
- - `parse_buildinfo()`: captures scalar metadata plus arrays (`buildenv`, `options`, `installed`).

### `sources/arch-packaging/devtools/src/mkarchroot.in`

- Status: `OK`
- Initial chroot creator for devtools workflows. Installs base packages into a new root and finalizes locale/machine-id/chroot markers.
- - Required args: `working-dir` plus package list.

### `sources/arch-packaging/devtools/src/pkgctl.in`

- Status: `OK`
- Unified command dispatcher for modern devtools workflows, replacing many legacy standalone scripts.
- - Sets `_DEVTOOLS_COMMAND='pkgctl'` for subcommand context and legacy warning suppression.

### `sources/arch-packaging/devtools/src/sogrep.in`

- Status: `OK`
- Searches repository link databases (`*.links.tar.gz`) to find packages linked against a target shared library name.
- - Cache root: `SOCACHE_DIR` (default `${XDG_CACHE_HOME:-~/.cache}/sogrep`).


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
