# Research: sources/arch-packaging/mkinitcpio/init_functions

## Purpose
Shared ash runtime library for early boot scripts (`init` and runtime hooks).

## Important symbols/config
- Cmdline parsing stack: `parse_cmdline`, `parse_cmdline_item`, `process_cmdline_param`, `getarg` with `/tmp/cmdline` cache.
- Device and mount support: `resolve_device`, `poll_device`, `major_minor_to_device`, `default_mount_handler`.
- Fsck handling: `fsck_device`, `fsck_root` with bitmask-based result interpretation and reboot/shell behavior.
- Hook execution: `run_hookfunctions` loads `/hooks/*` and runs specific entrypoints.
- Logging subsystem: `rdlogger_start`, `rdlogger`, `rdlogger_stop`, `set_log_option`, `log_kmsg`.
- Environment setup: `mount_setup` mounts proc/sys/dev/run and standard `/dev/*` symlinks.

## Dependencies
- Busybox ash plus `blkid`, `fsck`, `mount`, `mknod`, `reboot`, FIFOs, `/dev/kmsg` availability.

## Integration role
- Critical runtime primitives that make hook ecosystem and root device resolution work in initramfs.

## Risks
- Complex cmdline quoting/escaping and device-tag resolution can fail in edge cases.
- rdlogger redirection can alter visibility of diagnostics if misconfigured.

## Study notes
- `getarg` is modern retrieval path replacing legacy global cmdline variable reliance noted in changelog.
