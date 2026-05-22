# Research: sources/base-system/bluez/tools/btproxy.c

## Purpose
`btproxy` bridges HCI packet streams between a host-side endpoint (TCP/Unix/vhci) and a real controller user channel. It supports server and client/redirect modes plus optional ECC capability emulation.

## Important Symbols / Config
- `struct proxy`: duplex buffers/state for host<->device forwarding (`host_fd`, `dev_fd`, packet accumulators, shutdown flags).
- `host_read_callback()` / `dev_read_callback()`: parse H4 packet boundaries and forward complete frames.
- `setup_proxy()`: installs both fd handlers into `mainloop`.
- `open_channel()`: opens `HCI_CHANNEL_USER` and auto-skips busy controllers.
- ECC emulation path:
- `host_emulate_ecc()`: intercepts LE ECC-related commands (`LE_READ_LOCAL_PK256`, `LE_GENERATE_DHKEY`).
- `dev_emulate_ecc()`: patches `READ_LOCAL_COMMANDS` response bits to advertise ECC support.
- `open_vhci()`: creates a virtual controller through `/dev/vhci`.
- CLI: `--connect`, `--listen`, `--unix`, `--redirect`, `--index`, `--amp`, `--ecc`, `--debug`, `-z` (skip initial zero byte).

## Dependencies
- BlueZ shared: `mainloop`, `util`, `ecc`.
- HCI monitor structures from `monitor/bt.h`.
- Unix/TCP sockets and Linux virtual HCI device (`/dev/vhci`).

## Integration Role
- Test/emulation bridge between real hardware and virtual host stack.
- Useful for remote controller forwarding, CI setups, and HCI behavior experiments.

## Risks
- Uses fixed 4K packet buffers; malformed or unusually large streams can cause sync loss/disconnect.
- `-z` skip-first-zero is protocol workaround; if wrongly enabled it can corrupt first command framing.
- ECC emulation modifies capability semantics and can hide real controller limitations.

## Study Notes
- Server mode only accepts one active client (`client_active` guard pattern via connection lifecycle).
- Unknown packet types hard-fail and remove fds, favoring strictness over recovery.
