# Research: sources/base-system/bluez/doc/btmon-l2cap.rst

## Purpose
Describes how btmon tracks L2CAP channels across fixed CIDs, BR/EDR dynamic channels, and LE credit-based channels, with emphasis on protocol multiplexing and throughput interpretation.

## Important symbols/config
- Fixed CIDs: signaling (BR/EDR `0x0001`, LE `0x0005`), ATT `0x0004`, SMP `0x0006/0x0007`.
- Dynamic BR/EDR flow: Connection Request/Response, Configure Request/Response, PSM mapping.
- LE credit-based flow: LE Connection Request/Response with MTU/MPS/Credits; EATT on PSM `0x0027`.
- Throughput note: btmon `--analyze` speed is active-send-rate (`bytes*8/latency_sum`), not wall-clock app throughput.

## Dependencies
- L2CAP signaling semantics and PSM assignments.
- btmon analyze mode and btsnoop-analyzer behaviors.

## Integration role
Supports protocol attribution in captures (which upper-layer service is active) and helps avoid misreading channel-level performance metrics.

## Risks
- Misinterpreting analyze speed as end-user throughput can inflate performance claims.
- TX latency and RX latency are measured differently; direct comparison is unsafe.
- CID tracking errors in manual analysis can lead to wrong protocol-level conclusions.

## Study notes
- Strong practical grep recipes for channel creation, EATT detection, and parameter-update failures.
- Useful distinction between fixed and dynamic channels for rapid trace orientation.
