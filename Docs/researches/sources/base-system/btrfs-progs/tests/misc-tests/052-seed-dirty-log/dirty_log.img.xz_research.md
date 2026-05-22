# Research: sources/base-system/btrfs-progs/tests/misc-tests/052-seed-dirty-log/dirty_log.img.xz

## Purpose
Binary fixture used by `test.sh` to reproduce a Btrfs filesystem state with a dirty log, enabling deterministic negative-path testing of `btrfstune -S1`.

## Metadata and Provenance
- Path: `sources/base-system/btrfs-progs/tests/misc-tests/052-seed-dirty-log/dirty_log.img.xz`
- Size: `2140` bytes
- File type: `XZ compressed data, checksum CRC64`
- Repository context: Located beside `test.sh` in misc test case `052-seed-dirty-log`; extracted at runtime via `extract_image`.

## Dependencies
- Consumed by harness helper `extract_image` invoked in `test.sh`.
- Indirectly depends on decompression support in the test environment.

## Integration Role
- Provides reproducible on-disk state for regression testing without generating the state dynamically.
- Anchors correctness of the must-fail assertion in the paired shell test.

## Risks
- Binary content is opaque in plain-text review; semantic drift is hard to detect without specialized fs tooling.
- Small fixture updates can silently alter test meaning if not accompanied by rationale.
- Corruption or decompression issues can cause harness-level failures unrelated to `btrfstune` logic.

## Study Notes
- Given size and compression format, fixture is likely a compact crafted image rather than full production-scale sample.
- Best validated in conjunction with the paired script expectation: `btrfstune -S1` must fail on extracted image.
