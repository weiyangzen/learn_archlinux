# Research: sources/base-system/util-linux/tests/ts/blkid/images-pt/atari-primary.img.xz

Source group: `group-009399-9f206caea8c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `atari-primary.img.xz`
- **Purpose**: Fixture for `blkid` partition-table probing of a primary Atari label in `tests/ts/blkid/lowprobe-pt`.
- **Important observed expectations**: Decompresses to `5,242,880` bytes; expected output (`expected/blkid/lowprobe-pt-atari-primary`) reports `PT: atari`, one partition `#1` with `type='RAW'`.
- **Dependencies/integration**: Used by `lowprobe-pt` (`find ... images-pt/*.img.xz`), decompressed via `xz -dc`, then parsed by `TS_HELPER_PARTITIONS` (`sample-partitions`, from `libblkid/samples/partitions.c`).
- **Risks**: Opaque binary fixture; any libblkid output-format or Atari parser behavior change will break exact diff-based expectation matching.
- **Study notes**: No internal symbols are inspectable directly from provided bytes; behavior is inferred from expected test artifact.

### `atari-xgm.img.xz`
- **Purpose**: Atari-partition probing fixture covering a multi-entry Atari case.
- **Important observed expectations**: Decompresses to `5,242,880` bytes; expected output (`lowprobe-pt-atari-xgm`) has `PT: atari` and two `RAW` partitions (`#1`, `#2`).
- **Dependencies/integration**: Same `lowprobe-pt` + `sample-partitions` path as above; subtest name is `atari-xgm`.
- **Risks**: If Atari subtype handling changes, partition count/order may differ and fail golden output.
- **Study notes**: `xgm` meaning is not derivable from provided data; only validated observable is output structure.

### `bsd.img.xz`
- **Purpose**: Fixture for direct BSD disklabel probing.
- **Important observed expectations**: Decompresses to `4,456,448` bytes; expected output (`lowprobe-pt-bsd`) reports `PT: bsd`, `offset: 512`, partitions `#1` and `#2` with type code `0x7`.
- **Dependencies/integration**: Decompressed and parsed by `sample-partitions`; expected file keyed by subtest basename `bsd`.
- **Risks**: BSD label offset/type interpretation changes in libblkid may shift reported starts/sizes.
- **Study notes**: Useful baseline for “native BSD label” vs nested BSD-in-MBR fixture (`dos+bsd.img.xz`).

### `dasd-cdl.img.xz`
- **Purpose**: Fixture for DASD CDL partition-table detection (s390-style disklabel path).
- **Important observed expectations**: Decompresses to `20,971,520` bytes; expected output (`lowprobe-pt-dasd-cdl`) reports `PT: dasd`, `id=0X3726`, and named partitions with `type='NATIVE'`.
- **Dependencies/integration**: Same harness flow; exercises libblkid DASD parser and name/id reporting fields.
- **Risks**: Sensitive to formatting/casing (`0X...`, partition names) and parser changes for DASD metadata.
- **Study notes**: This fixture validates richer metadata fields (table id + partition names), not just geometry.

### `dasd-ldl.img.xz`
- **Purpose**: Fixture for DASD LDL probing path (contrasts with CDL).
- **Important observed expectations**: Decompresses to `20,971,520` bytes; expected output (`lowprobe-pt-dasd-ldl`) reports `PT: dasd`, `id=0X3526`, single partition entry.
- **Dependencies/integration**: Processed identically by `lowprobe-pt`; golden output keyed as `lowprobe-pt-dasd-ldl`.
- **Risks**: Regression risk in DASD subtype discrimination (CDL vs LDL) and id extraction.
- **Study notes**: Pair with `dasd-cdl` to study subtype-specific probe output differences.

### `dos+bsd.img.xz`
- **Purpose**: Hybrid fixture for nested partition probing (DOS/MBR containing BSD subpartitions).
- **Important observed expectations**: Decompresses to `8,388,608` bytes; expected output (`lowprobe-pt-dos+bsd`) reports root `PT: dos`, MBR partitions `#1/#2`, plus BSD subpartitions `#5/#6` marked `(freebsd)`.
- **Dependencies/integration**: Validates `blkid_partlist` behavior where root table and sub-table partitions coexist in output.
- **Risks**: High sensitivity to nested numbering/order and subtable tagging; common source of behavioral regressions.
- **Study notes**: Best fixture in this set for testing multi-layer partition-table integration logic.

### `gpt.img.xz`
- **Purpose**: GPT probing fixture with multiple named partitions and UUID/type metadata.
- **Important observed expectations**: Decompresses to `10,485,760` bytes; expected output (`lowprobe-pt-gpt`) reports `PT: gpt`, disk GUID, and 5 entries with names, per-partition UUIDs, and GPT type GUID strings.
- **Dependencies/integration**: Exercises libblkid GPT parser fields accessed in `sample-partitions.c` (`name`, `uuid`, `type_string`).
- **Risks**: UUID/name normalization or formatting changes can cause diff failures even if parsing is functionally correct.
- **Study notes**: Strong coverage for metadata-rich path versus legacy tables that expose fewer fields.

### `sgi.img.xz`
- **Purpose**: Fixture for SGI disklabel probing.
- **Important observed expectations**: Decompresses to `10,485,760` bytes; expected output (`lowprobe-pt-sgi`) reports `PT: sgi` with entries `#1`, `#2`, `#9`, `#11`.
- **Dependencies/integration**: Same lowprobe path; validates SGI parser handling of non-sequential partition numbers.
- **Risks**: Non-sequential/special SGI partition slots may be fragile under parser refactors.
- **Study notes**: Useful for checking partition-number semantics beyond simple contiguous numbering.

### `sun.img.xz`
- **Purpose**: Fixture for Sun disklabel probing.
- **Important observed expectations**: Decompresses to `10,485,760` bytes; expected output (`lowprobe-pt-sun`) reports `PT: sun` with two partitions (`0x83`, `0x82`).
- **Dependencies/integration**: Decompressed by `xz`, parsed by `sample-partitions`, compared against `expected/blkid/lowprobe-pt-sun`.
- **Risks**: Legacy-label parsing path; type/offset interpretation changes can alter expected geometry output.
- **Study notes**: Complements SGI/Atari/BSD fixtures to keep non-GPT/non-DOS label support covered in regression tests.

