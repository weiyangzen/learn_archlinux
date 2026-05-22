# Research: sources/base-system/bluez/doc/btmon-advertising.rst

- Purpose: Explains how btmon decodes LE advertising/scanning and periodic advertising payloads.
- Important symbols/config: AD type decoding table, extended advertising setup command sequence, LE Audio periodic advertising/Base announcement examples, grep automation snippets.
- Dependencies: HCI LE Meta events, extended advertising controller support, and btmon parsers for common AD structures.
- Integration role: Field guide for visibility into both received advertisements and local advertising configuration commands.
- Risks: Analysts may over-trust incomplete reports when data status/fragmentation is present; periodic advertising interpretation requires context of LE Audio roles.
- Study notes: Keep mapping between AD types and business meaning (UUID/name/manufacturer/service data) for faster triage.
