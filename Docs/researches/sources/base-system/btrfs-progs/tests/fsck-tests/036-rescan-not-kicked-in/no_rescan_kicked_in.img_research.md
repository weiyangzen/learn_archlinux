# Research: sources/base-system/btrfs-progs/tests/fsck-tests/036-rescan-not-kicked-in/no_rescan_kicked_in.img

## Purpose
Binary test fixture consumed by the fsck test harness for case `036-rescan-not-kicked-in`. It represents a crafted on-disk state used to validate that `btrfs check` does **not** emit a false qgroup accounting-difference error in this specific quota-rescan edge case.

## Metadata / Provenance
- Path: `sources/base-system/btrfs-progs/tests/fsck-tests/036-rescan-not-kicked-in/no_rescan_kicked_in.img`
- Size: `3072` bytes
- File mode: `-rw-r--r--`
- `file` type: `data` (no recognized container header by `file(1)`)
- SHA-256: `b753cfaea2623983870aebbc53a28fda641c9820e92778af64c8fc0cebafaaf4`
- Byte-level notes: starts with non-text binary header bytes; contains multiple compressed-looking blocks (e.g., zlib-like `78 da` markers) and long zero-filled regions, consistent with a compact synthetic filesystem image fixture.

## Important Symbols / Config
- Not source code; no callable symbols.
- Semantic identity is its filename and placement beside `test.sh`, which the harness discovers via `check_all_images`.

## Dependencies
- Consumed by `test.sh` in the same directory through the generic fsck test runner logic.
- Requires btrfs test tooling that can feed image files into `btrfs check`.

## Integration Role
- Acts as deterministic input data for regression coverage of an intermittent/power-loss-related quota-tree scenario described in `test.sh` comments.
- Enables the test to assert behavior from `btrfs check` without requiring probabilistic live reproduction.

## Risks
- Opaque binary fixture is hard to audit manually; accidental regeneration or corruption can silently change expected behavior.
- Very small image (`3 KiB`) implies highly synthetic structure; tool behavior differences across versions may expose brittleness.
- If hash/provenance is not tracked in CI docs, unexpected fixture drift may be hard to diagnose.

## Study Notes
- Keep this fixture byte-stable; treat as golden test data.
- If test starts failing after upstream btrfs changes, compare fixture hash first, then inspect check output expectations in harness logs.
- Consider documenting fixture creation workflow elsewhere if maintainers ever need to refresh it.
