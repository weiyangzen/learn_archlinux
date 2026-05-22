# Research: sources/base-system/bluez/monitor/ellisys.c

## Purpose
Implements optional UDP injection of monitor HCI traffic into Ellisys tooling format.

## Important Symbols / Config
- Globals: `ellisys_fd`, `ellisys_index` (single-index gating).
- Setup: `ellisys_enable(const char *server, uint16_t port)`.
- Data path: `ellisys_inject_hci(struct timeval *tv, uint16_t index, uint16_t opcode, const void *data, uint16_t size)`.
- Builds a fixed Ellisys injection header plus packet payload via `writev`.

## Dependencies
- Socket APIs (`AF_INET`, UDP connect/writev).
- `btsnoop.h` opcode constants to map TX/RX packet direction/type.

## Integration Role
- Called alongside normal monitor decode in `control.c` to mirror live/replayed traffic to external analyzer.
- Restricts output to first seen controller index for stream consistency.

## Risks
- Uses `inet_addr`; no DNS/IPv6 handling.
- If UDP send fails, only logs perror; no retry/backpressure.
- Single `ellisys_index` design may ignore multi-controller traces.

## Study Notes
- Timestamp conversion packs local date plus nanoseconds-from-midnight expected by Ellisys service format.
