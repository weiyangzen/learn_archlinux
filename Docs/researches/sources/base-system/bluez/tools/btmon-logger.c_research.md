# Research: sources/base-system/bluez/tools/btmon-logger.c

## Purpose
`btmon-logger` is a monitor-channel trace recorder. It opens `HCI_CHANNEL_MONITOR`, receives monitor frames, and writes them in BlueZ btsnoop format with optional rotation.

## Important Symbols / Config
- `struct monitor_hdr`: packed monitor header (`opcode`, `index`, `len`) parsed from monitor socket payloads.
- `data_callback()`: drains `recvmsg()` with ancillary timestamp handling (`SCM_TIMESTAMP`) and writes packets via `btsnoop_write_hci`.
- `open_monitor_channel()`: creates raw Bluetooth socket, binds monitor channel, enables `SO_TIMESTAMP` and `SO_PASSCRED`.
- `drop_capabilities()`: removes `CAP_NET_RAW` after socket setup.
- CLI options: `--basename`, `--parents`, `--limit`, `--count`.
- `create_dir()`: creates parent directories for service-run logging.

## Dependencies
- BlueZ shared components: `src/shared/mainloop.h`, `src/shared/btsnoop.h`, `src/shared/util.h`.
- Linux caps API (`linux/capability.h`) and Bluetooth socket stack (`AF_BLUETOOTH`, `BTPROTO_HCI`).

## Integration Role
- Long-running service-style capture helper for operational diagnostics.
- Integrates with systemd-style status signaling through `mainloop_sd_notify`.

## Risks
- `-p/--parents` is restricted to service context (`ppid == 1`); user confusion possible in interactive runs.
- Packet write path trusts monitor packet length fields from kernel channel; malformed data could truncate/skip records.
- If capability dropping fails, process may retain more privilege than intended.

## Study Notes
- Rotation behavior is delegated to `btsnoop_create(path, size_limit, max_count, BTSNOOP_FORMAT_MONITOR)`.
- The file records monitor opcodes/index values directly, preserving multi-controller context.
