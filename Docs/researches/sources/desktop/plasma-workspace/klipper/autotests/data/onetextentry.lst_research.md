# Research: sources/desktop/plasma-workspace/klipper/autotests/data/onetextentry.lst

Source group: `group-012622-dba24cbe42cd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/klipper/autotests/data/onetextentry.lst`

**Purpose**
- Binary test fixture representing a legacy Klipper `history2.lst` payload with one text-history scenario (actually two text entries).
- Used to validate migration from v2 history format to v3 SQLite/data-dir format.

**Important symbols / configuration (as observed + consuming code)**
- File size: `98` bytes.
- Top-level structure (per migrator code):
  - `quint32 crc` (`0x03CCACD2` in file bytes).
  - `QByteArray data` of length `0x5A` (90 bytes).
- Payload begins with version C-string: `"5.27.80\0"`.
- Then two `type == "string"` records with UTF-16-like Qt serialization:
  - `"Fushan Wen"`
  - `"clipboard"`
- Consumer expectations in test (`v3migrationtest.py`):
  - Migrated DB rows with text values above.
  - Deterministic UUIDs expected for those entries.

**Dependencies**
- Parsed by `plasma6.3-update-clipboard-database-2-to-3` via Qt `QDataStream`.
- CRC validated with `zlib` `crc32`; invalid CRC causes silent exit/no import.
- Migration output then validated by Python test against SQLite and emitted data files.

**Integration role**
- Acts as a minimal regression input for `history2.lst -> history3.sqlite` migration path in Klipper update tooling.
- Ensures text-clip import, MIME mapping, data file emission, and DB insertion ordering/timestamps work end-to-end.

**Risks**
- Opaque binary fixture is hard to maintain/review.
- Tight coupling to Qt `QDataStream` binary format and string encoding details.
- Any byte change (including CRC mismatch) makes migration no-op, potentially causing confusing test failures.
- Fixture implicitly encodes app/version-era assumptions (`5.27.80`).

**Study notes**
- To inspect safely: use `xxd` + migrator source together; treat it as serialized Qt stream, not plain text.
- Key parser flow is in `kconf_update/plasma6.3-update-clipboard-database-2-to-3.cpp` (`crc -> version -> typed records` loop).
- This fixture specifically exercises only `string` branch, not `url`/`image` branches (covered by other fixture `bug465225.lst`).

