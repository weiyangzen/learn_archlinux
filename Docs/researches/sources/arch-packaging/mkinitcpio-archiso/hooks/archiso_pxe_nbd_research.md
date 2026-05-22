# Research: sources/arch-packaging/mkinitcpio-archiso/hooks/archiso_pxe_nbd

## Purpose
PXE NBD transport hook that connects `/dev/nbd0` to remote NBD export and then boots via standard archiso mount path.

## Important symbols and config
- `run_earlyhook()`:
  - If `ip` and `archiso_nbd_srv` are present, runs `modprobe nbd` (manual module load).
- `run_hook()`:
  - Expands `archiso_nbd_srv` via `eval echo`.
  - Reads `archiso_nbd_name` (default `archiso`).
  - Exports `mount_handler=archiso_pxe_nbd_mount_handler`.
- `archiso_pxe_nbd_mount_handler(newroot)`:
  - Waits for `/dev/nbd0` with `poll_device`.
  - Connects with `nbd-client`.
  - If `copytoram != n`, uses non-persistent connect and forces `copytoram=y`.
  - Else uses `-systemd-mark -persist` to keep device available after pivot.
  - Exports `archisodevice=/dev/nbd0`, calls `archiso_mount_handler`, disconnects when `copytoram=y`.

## Dependencies
- Tools/modules: `modprobe`, kernel `nbd` module, `nbd-client`.
- mkinitcpio helpers: `getarg`, `poll_device`, `msg`, `launch_interactive_shell`.
- Depends on core `archiso_mount_handler`.

## Integration role
- Supplies network block device as `archisodevice` while preserving core archiso verification/mount logic.
- Balances persistence behavior with `copytoram` policy.

## Risks and edge cases
- `eval echo` expansion risk on untrusted kernel args.
- If NBD service/export name mismatch, boot drops to interactive shell.
- `copytoram` toggling can alter lifecycle unexpectedly versus user intent unless explicitly set `copytoram=n`.

## Study notes
- Early module load is explicit because autoload is unreliable in this boot context.
- `poll_device` loop prevents racing `nbd-client` against missing `/dev/nbd0` node.
