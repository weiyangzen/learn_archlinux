# Research: sources/base-system/bluez/tools/parser/bnep.c

## Purpose
`bnep.c` decodes BNEP frames (PAN profile transport), including control packets, extension headers, and optional Ethernet payload dispatch.

## Important symbols and config
- Packet/control constants: `BNEP_*` types and extension identifiers.
- Helpers: `get_macaddr`, `bnep_control`, `bnep_eval_extension`.
- Entry point: `bnep_dump` decodes header variants (general/compressed Ethernet forms).
- Payload protocol dispatch by Ethertype to `arp_dump` / `ip_dump` when verbose.

## Dependencies
- `parser.h` utilities and protocol sub-decoders.
- `net/ethernet.h` for Ethertype values.
- Called from `l2cap.c` on PSM `0x0f`.

## Integration role
Bridges PAN encapsulation to network-level trace output, enabling visibility into tunneled ARP/IP traffic over Bluetooth.

## Risks
- Control parser trusts embedded length fields; malformed extension chains can misalign pointer movement.
- Recursive extension handling (`bnep_eval_extension`) depends on extension bit correctness.

## Study notes
- Supports 802.1p VLAN-tagged payload stripping (`proto == 0x8100`) before payload decode.
- Non-verbose mode intentionally stops at raw payload dump for speed/noise control.
