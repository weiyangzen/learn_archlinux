# Research: sources/base-system/bluez/monitor/a2dp.c

## Purpose
`a2dp.c` is the BlueZ monitor-side parser for A2DP codec capability/configuration payloads embedded in signaling flows (typically via AVDTP handling in monitor). It decodes codec bitfields into human-readable output and handles both standard and vendor-specific codec descriptors.

## Important Symbols and Structures
- `struct bit_desc`: generic bit-to-string mapping helper used by all codec tables.
- `print_value_bits()` / `find_value_bit()`: reusable helpers for bitfield expansion and single-choice resolution.
- Codec IDs/macros:
  - Core: `A2DP_CODEC_SBC`, `A2DP_CODEC_MPEG12`, `A2DP_CODEC_MPEG24`, `A2DP_CODEC_VENDOR`.
  - Vendor IDs: aptX, FastStream, aptX LL/HD, LDAC, Opus (Google).
- `struct vndcodec vndcodecs[]`: central vendor codec dispatch table containing `(vendor_id, codec_id, name, cap_fn, cfg_fn)`.
- Public entry points (from header):
  - `bool a2dp_codec_cap(uint8_t codec, uint8_t losc, struct l2cap_frame *frame)`
  - `bool a2dp_codec_cfg(uint8_t codec, uint8_t losc, struct l2cap_frame *frame)`

## Dependencies
- Internal monitor helpers: `packet.h`, `display.h`, `l2cap.h`, `bt.h`.
- Shared utilities: `src/shared/util.h`.
- Bluetooth string conversion: `bt_compidtostr()`.
- L2CAP extraction primitives: `l2cap_frame_get_*`, `l2cap_frame_pull`.

## Integration Role
- Acts as a protocol sub-decoder, not a transport reader.
- Consumes `l2cap_frame` slices already positioned at codec-specific payloads.
- On unknown/unsupported codec payloads, it intentionally falls back to `packet_hexdump` + frame pull for observability rather than hard failure.

## Risks and Edge Cases
- `find_value_bit()` returns the first matching bit; multi-bit selections in malformed payloads can be underrepresented.
- Some vendor parsers are intentionally shallow (e.g., LDAC prints unknown 16-bit value only).
- Strict `losc` checks can reject partial/noncompliant traces; this is correct for decoder consistency but may hide partially captured traffic.
- For unknown vendor codec tuples, output degrades to raw hexdump (expected fallback).

## Study Notes
- Clear split between `*_cap` and `*_cfg` improves semantic fidelity in monitor output.
- Vendor extensibility is table-driven; adding a new vendor codec is low-friction.
- The file is printing-focused and state-free, making it safe for repeated decode calls.
