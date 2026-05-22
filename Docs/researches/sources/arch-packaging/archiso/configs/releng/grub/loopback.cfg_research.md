# Research: sources/arch-packaging/archiso/configs/releng/grub/loopback.cfg

## Purpose
GRUB loopback boot menu template for Archiso `releng` media when booting an ISO file from an existing disk/partition rather than booting the medium directly.

## Important symbols and config
- ISO discovery preamble:
  - `search --no-floppy --set=archiso_img_dev --file "${iso_path}"` locates device containing target ISO.
  - `probe --set archiso_img_dev_uuid --fs-uuid "${archiso_img_dev}"` extracts filesystem UUID for stable kernel arg usage.
- Platform label logic:
  - Same `archiso_platform` derivation as direct GRUB config (`UEFI`/`BIOS`/fallback).
- Boot defaults:
  - `default=archlinux`, `timeout=15`, `timeout_style=menu`.
- Core loopback boot entries:
  - Standard install entry passes:
    - `archisobasedir=%INSTALL_DIR%`
    - `img_dev=UUID=${archiso_img_dev_uuid}`
    - `img_loop="${iso_path}"`
  - Accessibility entry adds `accessibility=on`.
- Utility entries mirror `grub.cfg`:
  - Memtest variants, UEFI shell chainloaders, firmware setup, shutdown, restart.

## Dependencies
- Requires runtime variable `iso_path` to be set by caller/wrapper config.
- GRUB commands/modules: `search`, `probe`, `linux`, `initrd`, `chainloader`, `fwsetup`.
- Build-time placeholders from Archiso tooling:
  - `%ARCH%`, `%INSTALL_DIR%`.
- ISO payload layout must expose kernel/initramfs paths under `/%INSTALL_DIR%/boot/%ARCH%/`.

## Integration role
- Provides alternate boot path for “ISO on disk” workflows (e.g., multi-boot media, rescue utilities, chainloaded GRUB setups).
- Maintains near-identical menu/UX with direct-media `grub.cfg`, reducing operational divergence while swapping only media-location semantics.

## Risks and caveats
- If `iso_path` is unset/incorrect, initial `search` fails and all boot entries break.
- UUID-based `img_dev` assumes probed filesystem UUID remains stable and reachable at boot.
- Paths and utility file checks are absolute and packaging-sensitive; missing files remove entries.
- No explicit module load block here; reliability depends on parent GRUB environment already having required modules.

## Study notes
- Inline reference comment points to Super Grub Disk loopback pattern, indicating provenance of the ISO-loop approach.
- Main architectural difference from direct `grub.cfg` is replacement of `archisosearchuuid` with explicit `img_dev` + `img_loop` parameters.
- Strong menu parity with `grub.cfg` suggests deliberate maintenance strategy: shared operator-facing behavior across boot topologies.
