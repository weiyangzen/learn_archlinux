# Research: sources/base-system/bluez/monitor/att.h

## Purpose
Header declaring the monitor ATT packet decode entrypoint.

## Important Symbols and Structures
- Includes standard fixed-width and bool headers:
  - `#include <stdint.h>`
  - `#include <stdbool.h>`
- Exported API:
  - `void att_packet(uint16_t index, bool in, uint16_t handle, uint16_t cid, const void *data, uint16_t size);`

## Dependencies
- Caller must provide proper ATT/L2CAP context fields (`index`, direction, connection handle, CID, payload pointer/size).

## Integration Role
- Thin contract allowing upper monitor layers to feed ATT payloads into `att.c` without exposing internal parser state.

## Risks and Edge Cases
- No semantic documentation in header for parameter meaning; relies on monitor internals conventions.

## Study Notes
- Stable single-function interface despite very large implementation surface in `att.c`.
