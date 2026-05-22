# Research: sources/base-system/bluez/tools/avinfo.c

## Purpose
`avinfo` connects to remote AVDTP endpoint and prints discovered stream endpoints and capabilities, including rich A2DP codec parsing.

## Important Symbols and Config
- AVDTP primitives: `AVDTP_DISCOVER`, `AVDTP_GET_CAPABILITIES`, `AVDTP_PSM=25`.
- Parsers: `print_sbc`, `print_mpeg12`, `print_mpeg24`, `print_vendor`, aptX/FastStream/LDAC branches.
- Request pipeline: `avdtp_discover()` -> `avdtp_get_caps()` -> `print_caps()`.

## Dependencies
- BlueZ classic socket APIs: HCI route helpers + L2CAP socket connect.
- Codec metadata from `profiles/audio/a2dp-codecs.h`.

## Integration Role
- Human-readable introspection tool for remote A2DP/AVDTP capability verification.

## Risks
- Limited protocol validation; malformed capability lengths can still pass to partial parsing.
- Uses synchronous send/recv calls with no timeout control.
- Capability coverage is incomplete for some categories (`FIXME` placeholders).

## Study Notes
- Supports both little/big-endian bitfield layouts.
- Vendor codec parsing includes detailed known vendors and generic hex fallback.
- Source adapter selection via `-i` accepts `hciX` or address.
