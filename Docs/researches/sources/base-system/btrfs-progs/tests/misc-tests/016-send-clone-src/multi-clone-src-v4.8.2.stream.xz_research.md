# Research: sources/base-system/btrfs-progs/tests/misc-tests/016-send-clone-src/multi-clone-src-v4.8.2.stream.xz

## Purpose
This file is a compressed golden/reference Btrfs send stream used by the adjacent test to detect regressions in clone-source stream generation size. It represents output produced by an older (historically buggy) toolchain and is used as a size upper-bound comparator.

## Metadata and Provenance
- Path: `sources/base-system/btrfs-progs/tests/misc-tests/016-send-clone-src/multi-clone-src-v4.8.2.stream.xz`
- File type: `XZ compressed data, checksum CRC64`
- Compressed size: `2688` bytes
- SHA-256: `cf15c61cf823e530dc994f83921638c2998ace3739d1fe2ec0daaad9b1a396e6`
- XZ listing reports uncompressed size: about `6152.1 KiB` (`6299778` bytes)
- Decompressed stream header starts with `btrfs-stream`, consistent with a Btrfs send-stream payload.

## Important Symbols/Config
- No in-file symbols (binary artifact).
- Naming encodes version context: `v4.8.2` suggests historical kernel/userspace behavior baseline.

## Dependencies
- Consumed by `test.sh` through `extract_image` helper from the Btrfs test harness (`$TEST_TOP/common`).
- Requires `xz`/decompression capability in test environment via helper utilities.

## Integration Role
- Acts as fixture data for `016-send-clone-src/test.sh`.
- The test compares current generated stream size against this extracted reference stream size and fails if current output is larger.

## Risks
- Golden fixture drift risk: if current implementation intentionally changes stream encoding, this fixed artifact can cause false regressions.
- Opaque binary risk: difficult to audit semantic correctness without deep stream decoding tools.
- Portability risk: test assumptions rely on stable size comparisons across environments.

## Study Notes
- The fixture is intentionally small when compressed, but large decompressed; this is typical for repetitive send-stream data.
- Because assertion is size-based (`old >= new`), this artifact captures a performance/efficiency regression boundary more than functional correctness.
