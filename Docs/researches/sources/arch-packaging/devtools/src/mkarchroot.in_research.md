# Research: sources/arch-packaging/devtools/src/mkarchroot.in

## Purpose
Initial chroot creator for devtools workflows. Installs base packages into a new root and finalizes locale/machine-id/chroot markers.

## Important Symbols / Config
- Required args: `working-dir` plus package list.
- Options: `-U` (install via `pacman -U`), `-C/-M/-c/-f/-s`.
- Creates working directory (or btrfs subvolume) and lockfile.
- Package install via `unshare --mount pacstrap -M -c ...` with configured cache dirs.
- Writes locale defaults (`en_US`, `de_DE`, `LANG=C.UTF-8`), stores `CHROOT_VERSION` in `.arch-chroot`, runs `systemd-machine-id-setup`.
- Finishes by calling `arch-nspawn ... locale-gen`.

## Dependencies
`lib/common.sh`, `lib/archroot.sh`, `pacstrap`, `unshare`, `systemd-machine-id-setup`, `arch-nspawn`, btrfs tools.

## Integration Role
Bootstrap prerequisite for `makechrootpkg`/`archbuild`; defines the canonical root chroot image.

## Risks
- Refuses to proceed if target directory already exists.
- Root-level filesystem operations and optional subvolume creation are destructive if mis-targeted.

## Study Notes
`mkarchroot` is about environment seeding, while `makechrootpkg` handles iterative build copies and execution.
