# Research: sources/base-system/btrfs-progs/tests/fsck-tests/071-orphan-fst-entry/orphan_fst_entries.img.xz

## Purpose
Compressed filesystem image fixture for fsck test case `071-orphan-fst-entry`, used to validate repair/check behavior around orphan fs tree entry scenarios.

## Important Symbols / Config
- Artifact name: `orphan_fst_entries.img.xz`
- Compression/container: XZ stream with `CRC64` integrity check.
- Size profile (local): compressed `1864` bytes; uncompressed `3072` bytes (`xz -lv`).

## Dependencies
- Consumed by btrfs fsck test runner conventions for image-based test inputs under `tests/fsck-tests/`.
- Test execution behavior for lowmem repair is gated by sibling `.lowmem_repairable` marker and harness logic in `tests/common.local`.

## Integration Role
- Serves as the core input corpus for reproducing a specific metadata corruption/edge-case condition.
- Kept compressed in-repo to minimize footprint while preserving deterministic binary fixture bytes.

## Risks
- Binary fixture is opaque in code review; semantic intent depends on filename and external test knowledge.
- Small size suggests narrowly scoped coverage; may not represent broader orphan-entry variants.
- Corruption or accidental recompression can alter test behavior while remaining superficially valid as XZ.

## Study Notes
- Local metadata: regular file, size `1864` bytes, `file(1)` type `XZ compressed data, checksum CRC64`.
- Decompressed stream identifies as generic `data` (no self-describing filesystem magic surfaced by `file -` on pipe).
- Given binary nature, provenance should be tracked via adjacent test naming and harness conventions rather than inline documentation.
