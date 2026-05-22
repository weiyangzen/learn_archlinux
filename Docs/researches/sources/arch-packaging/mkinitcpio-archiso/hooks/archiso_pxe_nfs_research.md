# Research: sources/arch-packaging/mkinitcpio-archiso/hooks/archiso_pxe_nfs

## Purpose
PXE NFS transport hook that mounts an NFS export as `/run/archiso/bootmnt` and then delegates rootfs handling to `archiso_mount_handler`.

## Important symbols and config
- `run_hook()`:
  - Requires `ip` and `archiso_nfs_srv`.
  - Expands `archiso_nfs_srv` via `eval echo`.
  - Exports `mount_handler=archiso_nfs_mount_handler`.
- `archiso_nfs_mount_handler(newroot)`:
  - Ensures `/run/archiso/bootmnt` exists.
  - Reads optional `archiso_nfs_opt` and calls `nfsmount` with/without options.
  - On mount failure, prints error and opens interactive shell.
  - Forces `copytoram=y` unless user explicitly set `copytoram=n`.
  - Calls `archiso_mount_handler`.

## Dependencies
- Requires `nfsmount` and configured early networking (`ip=` flow, typically via `archiso_pxe_common`).
- Uses `getarg`, `msg`, `launch_interactive_shell` and core `archiso_mount_handler`.

## Integration role
- NFS-specific boot media provider that conforms to expected `bootmnt` layout for core hook.
- Hands off all checksum/signature/rootfs mounting to main archiso logic.

## Risks and edge cases
- `eval echo` expansion introduces shell-expansion surface from kernel args.
- NFS mount option misconfiguration (`archiso_nfs_opt`) can block boot before fallback shell.
- Implicit `copytoram` promotion may increase RAM usage when users expect streamed operation.

## Study notes
- Error handling is strict and interactive; unattended PXE installs should ensure NFS reachability/options are pre-validated.
- Hook is minimal by design; transport concerns are isolated from rootfs verification/mount internals.
