# Research: sources/base-system/bluez/monitor/avdtp.h

## Purpose
Minimal public interface for AVDTP monitor decoding.

## Important Symbols / Config
- `void avdtp_packet(const struct l2cap_frame *frame);`

## Dependencies
- Depends on `struct l2cap_frame` definition from monitor L2CAP layer.

## Integration Role
- Allows other monitor modules (typically L2CAP dispatch) to call AVDTP parser without exposing internals.

## Risks
- No versioning or feature flags; interface stability relies on source-level coordination.

## Study Notes
- Header intentionally thin; all protocol behavior lives in `avdtp.c`.
