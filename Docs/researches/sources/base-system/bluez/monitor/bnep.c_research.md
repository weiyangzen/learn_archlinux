# Research: sources/base-system/bluez/monitor/bnep.c

## Purpose
Decodes BNEP (Bluetooth Network Encapsulation Protocol) packets for monitor output, including control messages, compressed headers, extension chains, and Ethernet header metadata.

## Important Symbols / Config
- `struct bnep_frame` with packet `type`, `extension` flag, and parse frame.
- Macros: `GET_PKT_TYPE`, `GET_EXTENSION`.
- Global `uint16_t proto`: captured Ethernet protocol field.
- Main entry: `void bnep_packet(const struct l2cap_frame *frame)`.
- Tables:
- `bnep_table[]`: packet type -> decode handler.
- `bnep_control_table[]`: control subtype -> decode handler.

## Dependencies
- `l2cap.h` frame readers.
- `display.h`/`packet.h` for indentation, colors, and hexdumps.
- `bluetooth/uuid.h`, `sdp.h`, `keys.h` for UUID / profile name rendering paths.

## Integration Role
- Used when L2CAP traffic maps to BNEP PSM.
- Provides protocol-aware summaries for PAN setup/control and payload framing.
- Leaves payload protocol dissection mostly as hexdump (`TODO` for IP decode).

## Risks
- Uses a global `proto`; not thread-safe if reused across parallel decode contexts.
- Some UUID parsing paths cast into wider integers and skip bytes for 128-bit UUIDs; correctness depends on expected BNEP framing.
- Unknown extension/control types are dumped, not semantically parsed.

## Study Notes
- Extension chaining is recursive via `bnep_eval_extension()`.
- Direction controls color (`in` => magenta, `out` => blue), aiding quick trace scanning.
