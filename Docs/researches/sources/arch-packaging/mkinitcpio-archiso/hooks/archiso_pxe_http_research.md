# Research: sources/arch-packaging/mkinitcpio-archiso/hooks/archiso_pxe_http

## Purpose
PXE HTTP transport hook that downloads archiso rootfs artifacts into tmpfs (`httpspace`), bind-mounts them as boot media, and hands control to the main `archiso_mount_handler`.

## Important symbols and config
- `run_hook()`:
  - Requires both `ip` and `archiso_http_srv` args.
  - Forces `copytoram=y` (HTTP boot is treated as RAM-resident workflow).
  - Expands `archiso_http_srv` via `eval echo` and reads `archiso_http_spc` (default `75%`).
  - Exports `mount_handler=archiso_pxe_http_mount_handler`.
- `_curl_get(url,dst)`:
  - Downloads with `curl -L -f` into `/run/archiso/httpspace/${archisobasedir}${dst}/`.
  - Creates directories and falls back to interactive shell on failure.
- `archiso_pxe_http_mount_handler(newroot)`:
  - Mounts tmpfs `httpspace`.
  - Probes for `airootfs.sfs`; falls back to `airootfs.erofs`.
  - Downloads rootfs image plus optional `airootfs.sha512`, `.sig`, `.cms.sig` based on flags.
  - Bind-mounts `/run/archiso/httpspace` to `/run/archiso/bootmnt` and calls `archiso_mount_handler`.

## Dependencies
- Requires `curl` in initramfs.
- Relies on environment from main `archiso` hook (`arch`, `archisobasedir`, verification flags).
- Uses `mount`, mkinitcpio `getarg`, `msg`, `launch_interactive_shell`.

## Integration role
- Transport-specific prefetch layer for remote HTTP sources.
- Normalizes remote boot into local file layout expected by `archiso_mount_handler`.

## Risks and edge cases
- `eval echo` on server arg can expand unexpected shell content if cmdline is not trusted.
- RAM pressure risk if `archiso_http_spc` too small or image/signature set too large.
- Requires reliable HTTP range requests for type probe (`-r 0-0`).

## Study notes
- Rootfs format detection is network-probe-based, not directory listing based.
- Because `copytoram` is forced, late network teardown behavior from `archiso_pxe_common` becomes relevant.
