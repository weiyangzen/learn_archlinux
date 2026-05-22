# Research: sources/arch-packaging/devtools/src/makechrootpkg.in

## Purpose
Main clean-chroot build engine for Arch packages. It syncs/creates working chroot copies, downloads sources, builds with `makepkg` as non-root, collects artifacts, and optionally runs validation steps.

## Important Symbols / Config
- Defaults: `makepkg_args=(--syncdeps --noconfirm --log --holdver --skipinteg)`.
- Chroot lifecycle:
  - `sync_chroot()`: root -> copy via btrfs snapshot or rsync.
  - `delete_chroot()`: remove temporary copy.
- Build preparation:
  - `prepare_chroot()`: creates `builduser`, build dirs, makepkg config overrides, sudoers rule, generated `/chrootbuild` runner.
  - `download_sources()`: `makepkg --verifysource -o` as target user.
- Options include mounts (`-d/-D/-t`), update/clean (`-u/-c`), install local package (`-I`), temp chroot (`-T`), inspect mode (`-x`), post checks (`-n` namcap, `-C` checkpkg).
- Artifact handling: `move_products()`, `move_logfiles()`; ownership repaired to invoking user.

## Dependencies
`lib/common.sh`, `lib/archroot.sh`, `lib/valid-inspect.sh`, makepkg util libs, `arch-nspawn`, `rsync`, `sudo`, `pacman`, `namcap`, `checkpkg`.

## Integration Role
Core implementation behind most devtools/package build workflows; other scripts mainly prepare policy and delegate here.

## Risks
- Complex mutable state across chroot copies, mounts, and ownership changes.
- Requires root but enforces non-root `makepkg_user` for package build.
- Post-build `checkpkg` depends on repo package availability.

## Study Notes
This is the operational center of devtools packaging; understanding `prepare_chroot` and `nspawn_build_args` is key to debugging most build issues.
