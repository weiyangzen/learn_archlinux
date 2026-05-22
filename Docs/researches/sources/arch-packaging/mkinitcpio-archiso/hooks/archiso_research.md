# Research: sources/arch-packaging/mkinitcpio-archiso/hooks/archiso

## Purpose
Primary archiso initramfs hook that configures boot parameters, locates/mounts the ISO payload, verifies integrity/signatures, and mounts the live root using either dm-snapshot (`airootfs.img`) or overlayfs.

## Important symbols and config
- Entry points:
  - `run_hook()`: parses kernel args and exports `mount_handler=archiso_mount_handler`.
  - `archiso_mount_handler(newroot)`: full mount/verify/cow/copy-to-ram orchestration.
- Mount helpers:
  - `_mnt_dev(dev,mnt,flags,opts)`: robust device resolution and mount with interactive fallback.
  - `_mnt_fs(img,mnt)`: optional copy-to-ram of filesystem image then loop-mount read-only.
  - `_mnt_dmsnapshot(img,newroot,mnt)`: builds COW snapshot via `dmsetup snapshot`.
  - `_mnt_overlayfs(src,newroot,mnt)`: overlay lowerdir + upper/work dirs in cowspace.
- Discovery and verification:
  - `_search_for_archisodevice()`: scan removable then non-removable block devices for marker file.
  - `_verify_checksum()`: `sha512sum -c airootfs.sha512`.
  - `_verify_signature(sigfile)`: GPG verification against `/gpg` keyring.
  - `_verify_cms_signature(cms_sigfile,bootfile)`: OpenSSL CMS verify against `/codesign*.crt`.
- Key kernel args read with `getarg`:
  - `arch`, `archisobasedir`, `archisodevice`, `archisolabel`
  - `archisosearchuuid`, `archisosearchfilename`
  - `copytoram`, `copytoram_size`
  - `cow_*` (`cow_device`, `cow_label`, `cow_directory`, `cow_spacesize`, `cow_persistent`, `cow_flags`, `cow_chunksize`)
  - `checksum`, `verify`, `cms_verify`, `rootdelay`, `dm_snap_prefix`

## Dependencies
- Core tools: `mount`, `losetup`, `blockdev`, `dmsetup`, `du`, `awk`, `sha512sum`, `realpath`, `lsblk`, `truncate`, `rm`, `cp`.
- Optional/conditional: `pv` (progress copy), `gpg`, `openssl`.
- Relies on mkinitcpio runtime functions/vars: `getarg`, `resolve_device`, `poll_device`, `launch_interactive_shell`, `msg`, and parsed cmdline state.

## Integration role
- Acts as the central mount handler used directly or chained from PXE/loop hooks.
- Expects `/run/archiso/bootmnt/${archisobasedir}/${arch}` to contain `airootfs.sfs` or `airootfs.erofs` (plus optional signature/checksum files).
- Produces mounted live root at `newroot/` and manages cleanup (e.g., unmount boot medium when `copytoram=y`).

## Risks and edge cases
- Heavy fallback to interactive shell means automation can stall on failures (device resolution, mount, verification, copy errors).
- `copytoram=auto` heuristic assumes memory thresholds and non-optical media; may mis-predict on unusual hardware/mem reporting.
- CMS verification intentionally uses `-purpose any` due OpenSSL behavior; broader acceptance scope than strict code-signing intent.
- Persistent/non-persistent COW file lifecycle is nuanced; wrong `cow_*` settings can cause unexpected state retention or loss.

## Study notes
- Boot chain pattern: parameter parse in `run_hook()` -> set `mount_handler` -> call `archiso_mount_handler()` from init.
- Rootfs selection order is `.sfs` first, then `.erofs`.
- `cow_device` mount strategy (RO then remount RW) is designed to avoid conflicts when boot and COW are same device.
