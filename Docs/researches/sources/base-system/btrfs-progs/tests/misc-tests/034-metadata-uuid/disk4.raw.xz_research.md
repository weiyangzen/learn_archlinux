# Research: `sources/base-system/btrfs-progs/tests/misc-tests/034-metadata-uuid/disk4.raw.xz`

## File classification
- Path: `sources/base-system/btrfs-progs/tests/misc-tests/034-metadata-uuid/disk4.raw.xz`
- Type: XZ-compressed binary disk image (`CRC64` checked stream)
- Size: `77592` bytes compressed
- Uncompressed payload size: `524288000` bytes (500 MiB)
- SHA-256: `4ed75c7649c58551423f3cbe03ddc58653e54b18d38aadacf93e8802438a690d`

## Purpose and integration role
- Serves as a fixture for `034-metadata-uuid/test.sh` failure-recovery scenarios.
- Used in paired tests with `disk3.raw.xz`:
  - `failure_recovery "./disk3.raw.xz" "./disk4.raw.xz" check_completed`
  - `failure_recovery "./disk4.raw.xz" "./disk3.raw.xz" check_completed`
- Expected behavior from script comments: this image contains the `FSID_CHANGING` in-progress state; when paired with `disk3`, recovery should converge to completed `METADATA_UUID` state.

## Dependencies and runtime context
- Indirectly depends on test harness helpers (`extract_image`, `run_check`, loop setup) from `common` via `test.sh`.
- Consumed by `losetup`, then inspected by `btrfstune`/`btrfs inspect-internal dump-super` during validation.

## Risks and study notes
- Binary fixture is opaque in repository review; semantic understanding depends on script comments and observed assertions.
- Fixture drift risk: changing this image without updating assertions in `check_completed` can create silent logic mismatches.
- Provenance is test-local: appears alongside `disk1`-`disk8` set in the same directory, suggesting curated multi-device state snapshots.
