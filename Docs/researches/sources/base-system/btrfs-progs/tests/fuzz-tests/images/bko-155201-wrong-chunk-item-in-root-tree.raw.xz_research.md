# Research: sources/base-system/btrfs-progs/tests/fuzz-tests/images/bko-155201-wrong-chunk-item-in-root-tree.raw.xz

## Purpose
Binary fuzz-test artifact (compressed raw filesystem image) used to reproduce a specific parser/checker failure in Btrfs tooling.

## Important Symbols/Config
- File type: XZ compressed data, checksum CRC64.
- Size: 3696 bytes.
- Issue family inferred from naming/context: malformed-image-trigger.
- Paired explanatory note: `sources/base-system/btrfs-progs/tests/fuzz-tests/images/bko-155201-wrong-chunk-item-in-root-tree.raw.txt`.
- Compression metadata: Streams: 1.

## Dependencies
- xz-compressed raw Btrfs image artifact
- `btrfs-progs` userspace codebase

## Integration Role
Serves as the concrete regression/fuzz input consumed by local test harnesses and manual `btrfs check` reproductions.

## Risks
- Malformed-image regression artifact; primary risk is parser robustness gaps under adversarial metadata.

## Study Notes
- Use paired `.txt` note for reproduction context and expected failure mode.
