# Research: `sources/base-system/bluez/monitor/jlink.h`

## Purpose
Public interface for J-Link/RTT monitor support used by the btmon control layer.

## Important symbols/config
- `int jlink_init(void);`
- `int jlink_connect(char *cfg);`
- `int jlink_start_rtt(char *cfg);`
- `int jlink_rtt_read(void *buf, size_t size);`

## Dependencies
- Requires `size_t` (implicitly via compilation environment/includes in users of this header).

## Integration role
Acts as the abstraction boundary between generic monitor I/O control code and J-Link-specific implementation in `jlink.c`.

## Risks
- API uses mutable `char *cfg` contract for tokenization; misuse with string literals is unsafe.
- Header is minimal and does not document ownership/lifetime semantics of cfg buffers.

## Study notes
- Keep this API aligned with command-line `-J/-R` parsing conventions in monitor entrypoint logic.

