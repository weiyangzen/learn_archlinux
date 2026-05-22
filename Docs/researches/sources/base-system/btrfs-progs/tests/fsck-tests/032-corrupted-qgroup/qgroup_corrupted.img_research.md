# Research: sources/base-system/btrfs-progs/tests/fsck-tests/032-corrupted-qgroup/qgroup_corrupted.img

## Purpose
Binary test fixture consumed by the fsck test case `032-corrupted-qgroup`. It is intended to represent a Btrfs filesystem image with qgroup metadata corruption so `btrfs check` can validate detection/repair behavior.

## Important Metadata / Symbols
- Path: `sources/base-system/btrfs-progs/tests/fsck-tests/032-corrupted-qgroup/qgroup_corrupted.img`
- Size: `3072` bytes
- Mode: `-rw-r--r--`
- File type (`file`): `data` (non-text binary)
- Notable byte patterns from full dump:
- Starts with non-zero structured header-like bytes at offset `0x0000`.
- Large zeroed regions appear between structured segments.
- Multiple `0x78 0xDA` signatures (zlib-compressed blocks) appear at offsets such as `0x0400`, `0x04f4`, `0x05ff`, `0x06fd`, `0x07d0`, `0x08a4`.

## Dependencies
- Used indirectly by the test harness function `check_all_images` in sibling `test.sh`.
- Runtime dependency is external tool invocation via harness: `btrfs check` and `btrfs check --repair --force`.

## Integration Role
- Acts as deterministic input corpus for fsck regression coverage.
- The sibling script expects this image to fail plain check (detect corruption) and still permit qgroup repair path testing.

## Risks
- Binary fixture is opaque; accidental byte changes can silently alter expected failure mode.
- Small fixture size suggests targeted corruption; changes in `btrfs check` error paths may produce false negatives/positives if the fixture no longer triggers intended code path.
- If harness assumptions evolve (different error text/exit behavior), this fixture may remain valid but test logic can still fail.

## Study Notes
- Treat as provenance artifact, not hand-editable source.
- If debugging failures, compare with previous known-good hexdump and run isolated `btrfs check`/`--repair` workflows to confirm whether regression is in checker logic or fixture semantics.
