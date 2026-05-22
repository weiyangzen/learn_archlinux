# Research: sources/base-system/btrfs-progs/tests/fsck-tests/065-valid-log-tree/already-present.img.xz

## Purpose
Binary test fixture for fsck test `065-valid-log-tree`. This image represents a valid Btrfs log-tree state variant named "already-present", used to verify `btrfs check` does **not** emit false corruption alerts.

## Important Metadata
- Path: `sources/base-system/btrfs-progs/tests/fsck-tests/065-valid-log-tree/already-present.img.xz`
- Container type: XZ compressed data (CRC64)
- Size (compressed): 1312 bytes
- Size (uncompressed): 185344 bytes (181.0 KiB)
- SHA-256: `491d646416fb951540e2a55e25113e6e269433a45a46dab6ce4a1b9a6843cc4c`
- Integrity check: `xz -t` passes
- Content signal: decompressed stream contains Btrfs superblock magic marker `_BHRfS_M`

## Dependencies
- Consumed by `check_all_images` in the local `test.sh`.
- Runtime extraction/restore path depends on test harness functions from `sources/base-system/btrfs-progs/tests/common` (`extract_image`, `check_all_images`).
- Validated by `btrfs check` binary via `run_check` wrapper.

## Integration Role
One of three sibling fixtures (`already-present`, `compressed`, `hole`) iterated automatically by `check_all_images`. It contributes coverage for log-tree edge cases where structure is valid but potentially suspicious-looking to checker logic.

## Risks
- Opaque binary: semantic differences must be inferred from filename and behavior, not source text.
- Small compressed artifact but fixed binary payload; accidental regeneration or recompression may silently alter intended structure.
- If harness extraction behavior changes, this fixture could be interpreted differently.

## Study Notes
- Treat as canonical regression fixture for false-positive prevention in log-tree checking.
- For deeper analysis, mount or inspect decompressed image with Btrfs tooling in an isolated environment and compare checker output against sibling images.
