# Research: sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/keyed_data_ref_with_shared_leaf.img

## Purpose
Fixture for keyed data references interacting with shared metadata leaf structures (`with_shared_leaf`).

## Provenance & Metadata
- Path: `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/keyed_data_ref_with_shared_leaf.img`
- Size: 19,456 bytes
- Type: `data`
- SHA-256: `f02db034e08d3322a7787798e9f97008dbe805f8b1833ea14c6b80436bb50ce0`
- Signature bytes: `head16=8b669572e2255cbd0000000000000000`, `tail16=00000000000000000000000000000000`

## Important Symbols/Config
- Auto-discovered by `check_all_images` from extension `.img`.
- Restored through `btrfs-image -r`, then validated by local `check_image` wrapper.
- Filename distinguishes shared-leaf topology from reloc-leaf variant.

## Dependencies
- `tests/common` image extraction pipeline.
- `btrfs-image`, `btrfs check` binaries.

## Integration Role
Exercises fsck handling when reference paths traverse shared leaves, a known complexity area in extent backref logic.

## Risks
- Similar naming/size to reloc-leaf counterpart can hide scenario mix-ups if files are renamed incorrectly.
- Binary-only format limits quick peer review.

## Study Notes
- Same byte size as reloc-leaf case but different hash/signature tail context, indicating distinct crafted metadata graphs.
