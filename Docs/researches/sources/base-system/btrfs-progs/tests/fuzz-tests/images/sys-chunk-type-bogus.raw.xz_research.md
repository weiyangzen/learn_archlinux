# Research: sources/base-system/btrfs-progs/tests/fuzz-tests/images/sys-chunk-type-bogus.raw.xz

## Purpose
Compressed raw fuzz image for testing handling of bogus system-chunk type metadata associated with historical RAID56-path kernel BUG behavior.

## Important symbols/config
- File type: `XZ compressed data, checksum CRC64`
- Compressed size: `41524` bytes
- Uncompressed size (from `xz -lv`): `268435456` bytes (`256 MiB`)
- SHA-256: `d6997d636a266ddbceb06fecd8cfd11597e11861bb93ce73e032d4c096283da0`
- Linked descriptor: `sys-chunk-type-bogus.raw.txt`

## Dependencies
- Automatically consumed by fuzz harness scripts scanning `tests/fuzz-tests/images` with `check_all_images`.
- Tested through multiple btrfs-progs interfaces (`check`, `inspect-internal`, `rescue`, and `btrfs-image`).
- Requires local tools and permissions used by the test framework (`setup_root_helper`, scratch copy workflow in rescue tests).

## Integration role
Binary regression seed extending corpus coverage into chunk-type validation and downstream mapping/recovery code. Its role is to catch crashes and unsafe assumptions when malformed metadata is parsed.

## Risks
- Large expanded image size can increase test runtime and temporary storage pressure.
- Behavior may differ across kernel/userspace version combinations when run outside controlled CI.
- Without its companion `.txt`, provenance and expected failure class are easy to misinterpret.

## Study notes
- Size characteristics match other 256 MiB crafted images, suggesting common image template lineage.
- Valuable for defense-in-depth because it stresses both parsing and RAID56-adjacent logic through generic command sweeps.
- Keep checksums/versioned provenance to detect accidental corpus drift.
