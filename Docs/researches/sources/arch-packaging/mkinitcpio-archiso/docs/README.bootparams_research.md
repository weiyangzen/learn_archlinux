# Research: sources/arch-packaging/mkinitcpio-archiso/docs/README.bootparams

## Purpose
This document defines supported kernel/initramfs boot parameters for archiso hooks and releng runtime scripts, including local-media discovery, persistence/COW behavior, netboot transport settings, and post-boot mirror/script customization.

## Important Symbols / Config
- Core archiso discovery and layout (`hooks/archiso`):
  - `archisolabel`, `archisodevice`, `archisobasedir`
  - UUID/file probe path: `archisosearchuuid`, `archisosearchfilename`
- Rootfs handling:
  - `copytoram` (`y|auto`), `copytoram_size`
  - `checksum` self-test toggle
- Persistence/COW controls:
  - `cow_label`, `cow_device`, `cow_flags`, `cow_directory`
  - `cow_persistent` (dm-snapshot mode), `cow_spacesize`, `cow_chunksize`, `dm_snap_prefix`
- Architecture/signature:
  - `arch` override, `cms_verify` for CMS signature verification
- PXE common:
  - `ip`, `BOOTIF`, `copy_resolvconf`
- PXE backends:
  - NBD: `archiso_nbd_name`, `archiso_nbd_srv`
  - HTTP: `archiso_http_srv`, `archiso_http_spc`
  - NFS: `archiso_nfs_srv`, `archiso_nfs_opt` (+ listed implicit defaults)
- Loop-mount hook:
  - `img_label`, `img_dev`, `img_flags`, `img_loop`
- Releng script knobs:
  - `mirror` (including `mirror=auto` using `archiso_http_srv`)
  - `script` (local or remote via `http|https|tftp|ftp`)

## Dependencies
- Consumed by mkinitcpio archiso hooks: `archiso`, `archiso_pxe_common`, `archiso_pxe_nbd`, `archiso_pxe_http`, `archiso_pxe_nfs`, `archiso_loop_mnt`.
- Depends on transport/service availability when netbooting (HTTP/NFS/NBD endpoints).
- `script=` remote execution depends on network and protocol handlers in early/booted environment.

## Integration Role
- Acts as the runtime contract between bootloader kernel command line and archiso initramfs behavior.
- Unifies local ISO boot, loopback boot, and PXE modes under common parameter surfaces.
- Provides releng-level customization (`choose-mirror`) after base environment startup.

## Risks / Gotchas
- Parameter combinations can override each other (`archisosearchuuid` overrides `archisodevice`), causing unintended medium selection.
- `copytoram` and tmpfs sizing (`copytoram_size`, `archiso_http_spc`) can exhaust RAM on constrained systems.
- Persistent COW settings differ by backend (dm-snapshot vs overlayfs), so assumptions may silently fail.
- `script=` executes fetched content; remote source trust and integrity are critical.
- Typo risk is high because behavior is driven by exact kernel parameter names/values.

## Study Notes
- Model boot troubleshooting by hook domain: discovery, transport, COW, then releng scripts.
- Validate defaults before adding parameters; many are intentionally unset until needed.
- For network boot docs/automation, pair this file with `README.altbootmethods` to map transport setup to matching kernel args.
