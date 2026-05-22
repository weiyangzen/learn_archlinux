# Research: `sources/base-system/bluez/tools/parser/sdp.c`

## Purpose
Implements SDP PDU decoding, including data-element grammar parsing, UUID/attribute name resolution, continuation-state reassembly, and protocol descriptor extraction used to map RFCOMM/L2CAP traffic to higher protocols.

## Important Symbols / Config
- SDP PID constants (`SDP_SERVICE_SEARCH_REQ`, `SDP_SERVICE_ATTR_RSP`, etc.) and `sdp_pdu_hdr`.
- Data element parsing:
  - type/size model (`SDP_DE_*`, `sdp_siz_idx_lookup_table`)
  - `parse_de_hdr`, `print_de`, `print_des`, `print_string`, `print_uuid`, `print_int`
- Lookup tables:
  - UUID names: `sdp_uuid_nam_lookup_table`
  - Attribute IDs: `sdp_attr_id_nam_lookup_table`
- Continuation handling:
  - local frame buffer table (`FRAME_TABLE_SIZE=10`)
  - `frame_add`, `frame_get`
- `set_proto(...)` integration from `print_uuid(...)` when parsing Protocol Descriptor List values (PSM/channel+UUID association).

## Dependencies
- Internal parser framework: `parser.h` and shared protocol mapping APIs.
- Constants from `sdp.h`.

## Integration Role
- Decoder for L2CAP SDP channel traffic.
- Primary source of dynamic protocol mappings consumed later by RFCOMM parser for OBEX/PPP/SAP dispatch decisions.

## Risks / Edge Cases
- Recursive/iterative DE parsing trusts encoded lengths; malformed deep nesting can destabilize parsing.
- Continuation buffer table is small and static (10), with potential data loss under heavy concurrent sessions.
- Memory lifetime for buffered fragments is manual and can retain allocations longer than strictly needed.

## Study Notes
- Protocol descriptor parsing is not only cosmetic; it mutates parser routing state.
- Error paths print syntax errors and fall back to raw dumps, preserving observability.
