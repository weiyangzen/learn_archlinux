# Research: sources/base-system/bluez/monitor/avdtp.c

## Purpose
Implements AVDTP signaling/media packet decoding for BlueZ monitor output. It parses AVDTP headers, signal identifiers, capabilities, and selected service categories, then prints structured trace lines.

## Important Symbols / Config
- `struct avdtp_frame`: local parse state (`hdr`, `sig_id`, embedded `l2cap_frame`).
- Signal constants: `AVDTP_DISCOVER`, `AVDTP_SET_CONFIGURATION`, `AVDTP_DELAYREPORT`, etc.
- Category constants: `AVDTP_MEDIA_CODEC`, `AVDTP_CONTENT_PROTECTION`, etc.
- Main entry: `void avdtp_packet(const struct l2cap_frame *frame)`.
- Core dispatcher: `avdtp_signalling_packet()`.
- Category decoders: `service_media_codec()` (delegates to A2DP), `service_content_protection()`.

## Dependencies
- `l2cap.h` helpers (`l2cap_frame_get_*`, `l2cap_frame_pull`).
- `packet.h`/`display.h` for formatted output and hexdump.
- `a2dp.h` (`a2dp_codec_cfg`, `a2dp_codec_cap`) for codec-specific decoding.
- `packet_has_filter(PACKET_FILTER_SHOW_A2DP_STREAM)` for stream dump filtering.

## Integration Role
- Invoked from L2CAP channel decoding path when AVDTP traffic is identified.
- Converts protocol bytes into human-readable protocol semantics (SEP IDs, caps, reject causes).
- Bridges AVDTP media codec payloads to A2DP decoder logic.

## Risks
- Fragmented signaling packets are not fully reassembled (`TODO` paths); start/continue/end fragments may only be dumped.
- Some signals remain partially decoded (`SECURITY_CONTROL` payloads dumped raw).
- Robustness depends on frame-size checks; malformed traffic still possible to present as generic errors.

## Study Notes
- `is_configuration_sig_id()` controls whether codec bytes are treated as capability vs configuration.
- `decode_capabilities()` is central and loops service categories until frame exhaustion.
- Error mapping (`error2str`) is useful for spec cross-reference during debugging.
