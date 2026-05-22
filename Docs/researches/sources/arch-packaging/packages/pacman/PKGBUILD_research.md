# Research: sources/arch-packaging/packages/pacman/PKGBUILD

## Purpose
Canonical Arch packaging script for building, testing, patching, and installing pacman with Arch-specific defaults.

## Important Symbols / Config
- Versioning: `pkgver=7.1.0.r9.g54d9411`, `pkgrel=2`, `_git_tag=7.1.0`, `_git_patch_level_commit=54d9411...`.
- Source strategy: signed git tag checkout, two remote patch URLs, one local crash-fix patch, plus config payload files.
- `prepare()` verifies patch-level commit descends from annotated tag, rebases to that commit, then applies/reverts patches by filename rule (`revertme-*` uses reverse patching).
- `build()` uses Meson with docs+doxygen enabled and explicit shell/ldconfig paths.
- `check()` runs `meson test`.
- `package()` installs built artifacts plus Arch config files and sysusers file; also creates systemd socket wants symlinks for `dirmngr`, `gpg-agent*`, `keyboxd` tied to `/etc/pacman.d/gnupg` instance.

## Dependencies
- Build-time: `asciidoc`, `doxygen`, `git`, `meson`.
- Check-time: `fakechroot`, `python`.
- Runtime: shell/coreutils/curl/gpg stack/libarchive/openssl/systemd plus `pacman-mirrorlist` and `libmakepkg-dropins`.
- Relies on patch utility and Git history shape for prepare-phase logic.

## Integration Role
Primary orchestrator that converts upstream pacman source into Arch-distributed package layout and behavior, including system integration defaults.

## Risks
- Rebase-based patch-level pinning can fail if upstream history is rewritten or commit no longer descendants tag.
- Dynamic patch discovery (`grep '.patch'`) may capture unintended entries if source array changes format.
- Systemd socket symlink assumptions couple package behavior to unit naming conventions in `gnupg` stack.

## Study Notes
- `backup` entries ensure user-edited config survives upgrades.
- This PKGBUILD intentionally enables debug/lto behavior through default makepkg config installed alongside package.
