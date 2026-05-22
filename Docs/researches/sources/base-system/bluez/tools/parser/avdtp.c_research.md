# Research: sources/base-system/bluez/tools/parser/avdtp.c

## Purpose
`avdtp.c` parses AVDTP signaling and media packet headers, including codec capability blocks for A2DP/VDP streams.

## Important symbols and config
- Mappers: `si2str` (signal identifier), `pt2str`, `mt2str`, `media2str`, `codec2str`, `vndcodec2str`, `cat2str`.
- Capability parser: `capabilities` decodes category payloads (SBC, MPEG, AAC, vendor-specific like aptX/LDAC).
- Signal handlers: `discover`, `get_capabilities`, `set_configuration`, `get_configuration`, `reconfigure`, etc.
- Entry point: `avdtp_dump` with two branches by `frm->num` (signaling vs media style framing).

## Dependencies
- `parser.h` for frame IO and formatting.
- Invoked from `l2cap.c` for PSM `0x19`.

## Integration role
Provides rich stream-capability introspection in bt monitor output, especially helpful for diagnosing A2DP negotiation.

## Risks
- Capability parsing assumes length consistency; malformed vendor blocks can skew parsing.
- Vendor codec recognition is hard-coded to specific `(vendor, codec)` pairs.

## Study notes
- `security` responses are raw hex-dumped rather than semantically interpreted.
- Final `raw_dump(level, frm)` in `avdtp_dump` leaves residual bytes visible, helpful for reverse engineering.
