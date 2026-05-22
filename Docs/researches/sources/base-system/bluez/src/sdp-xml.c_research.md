# Research: sources/base-system/bluez/src/sdp-xml.c

## Purpose
Bidirectional translation between SDP record structures and XML representation used by profile registration/config tooling.

## Important symbols/config
- Parser context: `struct context_data`, stack nodes `struct sdp_xml_data`.
- Parse entry: `sdp_xml_parse_record(const char *data, int size)` using GLib `GMarkupParser`.
- Serialization entry: `convert_sdp_record_to_xml(...)`.
- Type parsers: UUID, integer widths, text/url (normal or hex encoding), sequence/alternate handling.
- Size logic: `compute_seq_size` and DTD promotion (`SEQ8->SEQ16->SEQ32`, same for ALT).

## Dependencies
- GLib markup parser.
- BlueZ SDP allocation/extraction APIs (`sdp_data_alloc`, `sdp_attr_add`, `sdp_pattern_add_uuid`, etc.).

## Integration role
Core formatter/parser for external profile SDP XML strings and internal record export.

## Risks
- Input parsing is permissive in places and string-heavy; malformed XML may fail late.
- XML escaping/unescaping logic is handcrafted and historically fragile for edge characters.

## Study notes
- `encoding="hex"` text paths are explicitly supported.
- Parser updates record service-pattern UUIDs as UUID elements are parsed, influencing subsequent search behavior.
