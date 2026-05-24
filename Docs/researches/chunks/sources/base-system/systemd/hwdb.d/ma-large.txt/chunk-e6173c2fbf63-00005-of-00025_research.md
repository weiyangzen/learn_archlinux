## `sources/base-system/systemd/hwdb.d/ma-large.txt` (chunk `e6173c2fbf63-00005-of-00025`)

### Purpose
This chunk is part of a large MAC/OUI vendor mapping table: it maps 24-bit prefixes to organization names (and often postal address metadata). It is reference data, not executable logic.

### Important symbols / configuration patterns
- Repeating record shape:
  - `XX-XX-XX   (hex)    <Vendor>`
  - `XXXXXX     (base 16) <Vendor>`
  - Optional multi-line address + country code.
- Two equivalent key encodings are stored per entry (`AA-BB-CC` and `AABBCC`), likely to support multiple lookup/parser formats.
- Data includes:
  - Legacy OUIs (very old vendors) and modern OUIs (Apple, Huawei, Espressif, Cisco, HPE, etc.).
  - Special holder names like `IEEE Registration Authority` and `Private`.
  - Multiple OUIs per vendor (large repeated blocks, e.g., Commscope/Sagemcom/Huawei).

### Dependencies
- Upstream OUI authority data (IEEE RA and vendor submissions) is the implied source dependency.
- Consumed by systemd hwdb tooling and udev/network identity paths that enrich device/vendor identification from MAC prefixes.

### Integration role
- Acts as a lookup corpus in the systemd hardware database stack.
- Supports human-readable vendor attribution for network interfaces/devices from MAC address prefixes in userspace diagnostics and inventory flows.

### Risks / quality concerns seen in this chunk
- Data hygiene issues are visible:
  - Typos/inconsistent casing (`Electornics`, mixed capitalization).
  - Encoding artifacts (`?zmir`, odd punctuation/fullwidth commas).
  - Inconsistent country/address formatting and occasional likely-wrong country tags.
- Possible staleness/renames due to mergers/acquisitions (historical + modern names coexist).
- Chunk boundary truncation:
  - Starts mid-stream and ends mid-record (`A8-F5-E1 ... Shenzhen Shokz Co., L`), so per-chunk validation must tolerate incomplete edges.

### Study notes
- For downstream parsing, treat vendor/address lines as free-form text and key only on OUI lines.
- Dedup/normalization should be done carefully; repeated vendor labels with different OUIs are expected and valid.
- If building analyzers, explicitly handle:
  - `IEEE Registration Authority` entries,
  - `Private` entries,
  - malformed/partial trailing records at chunk boundaries.
