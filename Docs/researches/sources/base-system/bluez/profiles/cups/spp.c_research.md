# Research: sources/base-system/bluez/profiles/cups/spp.c

## Purpose
Implements Serial Port Profile (SPP) print fallback over Bluetooth RFCOMM for the CUPS backend.

## Important symbols/config
- Public entry: `spp_print(bdaddr_t *src, bdaddr_t *dst, uint8_t channel, int fd, int copies, const char *cups_class)`.
- Transport setup:
  - socket: `PF_BLUETOOTH`, `SOCK_STREAM`, `BTPROTO_RFCOMM`.
  - bind to source adapter (`rc_channel = 0`), connect to target RFCOMM channel.
- Print loop:
  - optional `lseek` reset per copy for file-backed jobs.
  - stream file/stdin bytes directly via `write`.
- Signal behavior:
  - ignores `SIGTERM` when printing from stdin (`fd == 0`) to avoid interruption.

## Dependencies
- Linux Bluetooth RFCOMM stack headers.
- POSIX file/socket I/O and signals.
- CUPS backend status constants from `cups.h`.

## Integration role
Used by `main.c` either when URI explicitly requests `spp` or when automatic protocol selection falls back from HCRP discovery failure. It provides the simpler single-channel transport path.

## Risks
- `sigaction` branch also references undeclared `action` symbol in this file’s visible scope.
- No write retry/partial-write loop; assumes single `write` returns full `len`.
- Minimal protocol-level feedback; device-side flow control/errors are not surfaced beyond socket failure.
- In class mode, caller behavior may convert transient link failures into backend failover outcomes.

## Study notes
- SPP path is simpler but less feature-rich than HCRP (no credit/status protocol).
- Useful baseline when isolating whether failures are HCRP-specific vs general Bluetooth transport issues.
