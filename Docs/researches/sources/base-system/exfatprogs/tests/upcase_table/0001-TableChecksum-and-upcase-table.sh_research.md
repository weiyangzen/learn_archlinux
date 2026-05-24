# Research: sources/base-system/exfatprogs/tests/upcase_table/0001-TableChecksum-and-upcase-table.sh

Source group: `group-002047-2a409a76d621`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/exfatprogs/tests/upcase_table/0001-TableChecksum-and-upcase-table.sh`

- **Purpose**: Creates a fresh 32MiB exFAT image, then deliberately corrupts both the Upcase table entry checksum field and one byte in the actual Upcase table data.
- **Important symbols/config**:
  - `img=${1:-"exfat.img"}`: optional target image path.
  - Geometry/metadata parsed from `dump.exfat`: `clu_heap_off`, `upcase_clu`, `clu_size`, `sector_size`, `upcase_entry_off`.
  - `checksum_off=upcase_entry_off+4`: assumes checksum field location in Upcase dir entry.
  - `upcase_off=((upcase_clu-2)*clu_size + clu_heap_off*sector_size)`: translates start cluster to byte offset.
- **Dependencies**: `truncate`, `mkfs.exfat`, `dump.exfat`, `grep`, `cut`, shell arithmetic, `printf`, `xxd`.
- **Integration role**: Negative-test fixture generator for validation logic that should detect Upcase metadata/data mismatch/corruption.
- **Risks**:
  - Fragile parsing of human-readable `dump.exfat` output labels.
  - Whitespace in parsed values may affect arithmetic in stricter shells.
  - Field offsets (`+4`) are format-assumption sensitive.
- **Study notes**:
  - Good example of computing on-disk offsets from filesystem metadata.
  - Corrupts both descriptor (`TableChecksum`) and payload, enabling multi-failure-path testing.

---

### `sources/base-system/exfatprogs/tests/upcase_table/0002-FirstCluster.sh`

- **Purpose**: Produces an exFAT image and corrupts the Upcase entry `FirstCluster` field.
- **Important symbols/config**:
  - `upcase_entry_off` from `dump.exfat`.
  - `start_clu_off=upcase_entry_off+20`: presumed byte offset of `FirstCluster`.
  - Writes `0x00` at that offset.
- **Dependencies**: Same core toolchain (`truncate`, `mkfs.exfat`, `dump.exfat`, text tools, `xxd`).
- **Integration role**: Isolates start-cluster corruption case for parser/fsck validation behavior.
- **Risks**:
  - Single-byte overwrite may only partially corrupt a multi-byte field (depends on endianness/field width).
  - Same dump-output parsing fragility as other scripts.
- **Study notes**:
  - Offset `+20` implies shared understanding of Upcase entry layout; this should stay aligned with exFAT spec and tool implementation.

---

### `sources/base-system/exfatprogs/tests/upcase_table/0003-DataLength.sh`

- **Purpose**: Corrupts the Upcase entry `DataLength` field in a new exFAT image.
- **Important symbols/config**:
  - `size_off=upcase_entry_off+24`: presumed `DataLength` offset.
  - Writes `0x00` at `size_off` and `size_off+1` (two bytes zeroed).
- **Dependencies**: Same utilities and parsing pattern as companion tests.
- **Integration role**: Targets length-consistency checks for Upcase table metadata.
- **Risks**:
  - Only first two bytes of likely 64-bit length are zeroed; may create subtle rather than total invalidity.
  - Behavior can vary by validator strictness.
- **Study notes**:
  - Useful for testing partial-field corruption handling, not just fully nonsensical values.

---

### `sources/base-system/exfatprogs/tests/upcase_table/0004-EntryType.sh`

- **Purpose**: Corrupts the Upcase directory entry type byte.
- **Important symbols/config**:
  - Writes `0x7F` at `upcase_entry_off` (entry first byte / `EntryType`).
- **Dependencies**: Standard image creation + metadata extraction + `xxd` byte patching.
- **Integration role**: Tests recognition/rejection path for invalid or unexpected Upcase entry type.
- **Risks**:
  - Depends on exact interpretation of `0x7F` in implementation (invalid vs reserved handling path).
  - Same dependence on `dump.exfat` string format for locating entry offset.
- **Study notes**:
  - Clean minimal mutation case: only type byte changed, so failures can be attributed to entry classification logic directly.

