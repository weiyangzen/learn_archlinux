# Research: sources/base-system/bluez/tools/parser/cmtp.c

## Purpose
`cmtp.c` reassembles segmented CMTP messages and forwards complete CAPI payloads for decode.

## Important symbols and config
- Reassembly table: `table[TABLE_SIZE]` keyed by `(handle, cid)` and segmented by `bid` (0..15).
- Memory/segment helpers: `add_segment`, `get_segment`, `free_segment`.
- Segment-state label mapper: `bst2str`.
- Entry point: `cmtp_dump` parses CMTP block headers, accumulates fragments, and triggers `capi_dump` on completion.

## Dependencies
- `parser.h` and C runtime memory helpers.
- Calls `capi_dump` unless filtered.
- Routed from `l2cap.c` when SDP-resolved protocol is CMTP.

## Integration role
Critical reassembly shim: converts fragment-level transport into complete CAPI frames.

## Risks
- Fixed table sizes (`TABLE_SIZE=10`, `bid<=15`) can drop data under high concurrency.
- Reassembly storage is mutable global state; stale entries may persist until explicitly freed.

## Study notes
- Header high bits decide CMTP length field width (8-bit vs 16-bit).
- On non-complete/error states, segments are either retained or purged by `free_segment` logic.
