# Research: sources/arch-packaging/devtools/src/archbuild.in

## Purpose
Build orchestration wrapper that derives target repo/arch from invoked command name (for example `extra-x86_64-build`) and runs `makechrootpkg` with official defaults.

## Important Symbols / Config
- Command-name parsing sets `repo`, `arch`, special `multilib` handling.
- `base_packages=(base-devel)` plus optional `multilib-devel`.
- Repo/arch-specific config selection:
  - `@pkgdatadir@/pacman.conf.d/${repo}[ -${arch}].conf`
  - `@pkgdatadir@/makepkg.conf.d/${arch|repo-arch}.conf`
- Auto chroot recreation when `.arch-chroot` version mismatches `CHROOT_VERSION`.
- Default `makechrootpkg_args=(-c -n -C)` plus arch mount overlays from `mount.d`.

## Dependencies
`lib/common.sh`, `lib/archroot.sh`, `mkarchroot`, `arch-nspawn`, `makechrootpkg`, `setarch`.

## Integration Role
Primary developer-facing entrypoint for official-style clean chroot builds per repository target.

## Risks
- Behavior depends heavily on executable naming convention.
- Destructive cleanup of old chroot copies when recreating.
- Requires root and healthy chroot tree under `/var/lib/archbuild` (or `-r`).

## Study Notes
This script is mostly policy glue: target resolution, config selection, chroot lifecycle, then delegation to `makechrootpkg`.
