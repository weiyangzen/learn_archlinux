# Research: sources/base-system/bluez/tools/parser/avrcp.c

## Purpose
`avrcp.c` is a comprehensive AVRCP control + browsing decoder, covering AV/C framing, vendor-dependent PDUs, media player/folder/item metadata, and notification payloads.

## Important symbols and config
- Large constant space: ctype, subunit, opcode, panel operations, PDU IDs, event IDs, status codes, attribute IDs.
- Global continuation state: `static struct avrcp_continuing { num, size; }` for fragmented attribute responses.
- Core entry points: `avrcp_dump`, `avrcp_control_dump`, `avrcp_browsing_dump`, `avrcp_pdu_dump`.
- Extensive helper decoders: player settings, capabilities, element attributes, notifications, folder/media items, search/path operations.

## Dependencies
- `parser.h` for parsing utilities.
- Routed by `avctp.c` for AVCTP PID/PSM-specific paths.

## Integration role
This file is the AVRCP protocol brain: it converts opaque control/browsing packets into actionable metadata for debugging remote-control and media-browsing behavior.

## Risks
- Uses static continuation state across packets; interleaved sessions/streams can cause cross-talk in traces.
- Some text fields use printable substitution (`.`) and fixed assumptions on lengths; malformed frames can still confuse downstream decode.
- Contains typos/legacy strings (for example some labels like "Suffle", "Albuns") that can affect polish but not logic.

## Study notes
- Control channel (`PSM 0x17`) and browsing channel (`PSM 0x1B`) are parsed by distinct paths.
- Many handlers branch by command vs response using `ctype` or AVCTP header direction bit.
- File is a key reference for end-to-end AVRCP 1.4+ behavior in BlueZ tooling.
