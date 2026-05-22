# Research: sources/arch-packaging/archiso/docs/README.profile.rst

## Purpose
Defines the Archiso profile contract for image building. It explains required/optional profile files, build and boot mode knobs in `profiledef.sh`, package list files, pacman config behavior overrides, rootfs overlay semantics, and boot loader template substitution rules.

## Important Symbols And Config
- `profiledef.sh` core identity fields: `iso_name`, `iso_label`, `iso_publisher`, `iso_application`, `iso_version`, `install_dir`.
- Build control: `buildmodes` (`bootstrap`, `iso`, `netboot`) and `bootmodes` (`bios.syslinux`, `uefi.grub`, `uefi.systemd-boot`).
- Architecture and package inputs: `arch`, `packages`, `bootstrap_packages`, `pacman_conf`.
- Rootfs image and compression controls: `airootfs_image_type` (`squashfs`, `ext4+squashfs`, `erofs`), `airootfs_image_tool_options`, `bootstrap_tarball_compression`.
- Permission override map: `file_permissions` as `path -> uid:gid:mode`, with recursive behavior for directory keys ending in `/`.
- Template identifiers used in bootloader configs: `%ARCHISO_LABEL%`, `%INSTALL_DIR%`, `%ARCH%`, plus fixed `%ARCHISO_UUID%` and `%ARCHISO_SEARCH_FILENAME%`.

## Dependencies
- Tooling/process dependencies: `mkarchiso`, `pacstrap`, `pacman` behavior (`RootDir`, `DBPath`, `LogFile` implications), image tools (`mksquashfs`, `mkfs.erofs`).
- Package dependencies called out by the doc: `mkinitcpio` and `mkinitcpio-archiso` are mandatory for ISO package lists.
- Bootloader directory dependencies by selected boot mode:
  - `efiboot/` for `uefi.systemd-boot`
  - `syslinux/` for `bios.syslinux`
  - `grub/` for `uefi.grub`

## Integration Role
- Serves as the canonical operator/developer guide for authoring Archiso profiles.
- Bridges top-level profile structure (`airootfs`, packages files, bootloader dirs) with `mkarchiso` runtime expectations.
- Documents non-obvious normalization/override behavior in `pacman.conf`, reducing host/profile mismatch during build.

## Risks And Footguns
- `install_dir` hard constraint (max 8 chars, `[a-z0-9]`) can silently break assumptions in custom profiles.
- Mis-specified package file names (arch-specific fallback logic) can produce incomplete images.
- `airootfs` ownership is not preserved; without `file_permissions`, sensitive files may have unintended modes.
- Pacman config keys are rewritten/removed by build logic; profile authors may incorrectly assume their `pacman.conf` is used verbatim.
- Bootloader templating scope differs by loader (`efiboot` template support excludes `loader.conf`), easy to misconfigure.

## Study Notes
- Read together with specific profile examples (e.g., releng profile) to map abstract variables to concrete files.
- Highest-value mental model: `profiledef.sh` chooses artifact modes and boot plumbing; top-level directories/files supply mode-specific payload.
- For troubleshooting, verify in order: mode selection, required directories for chosen boot mode, package file resolution, then permission overrides.
