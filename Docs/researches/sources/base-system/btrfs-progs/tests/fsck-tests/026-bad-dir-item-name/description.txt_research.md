# Research: sources/base-system/btrfs-progs/tests/fsck-tests/026-bad-dir-item-name/description.txt

## Purpose
This file explains the corruption scenario encoded in `default_case.img.xz` for fsck test case `026-bad-dir-item-name`.

## Important Symbols / Data Points
- Documents fs tree dump snippet with key records:
  - `DIR_ITEM` key `(256 DIR_ITEM 751495445)`
  - filename `foor.WvG1c1Td` marked as hash mismatch with the key
  - matching related records: `DIR_INDEX`, `INODE_ITEM`, `INODE_REF` for inodes 259 and 260
- Explicit statement of test objective: verify `btrfs check` can detect and repair the inconsistency.

## Dependencies
- Human-readable companion metadata for the binary image artifact.
- Operationally tied to generic fsck harness flow (`tests/fsck-tests.sh` + `tests/common`) that executes detection/repair/verification against the image.

## Integration Role
Acts as case-level design/provenance documentation for an image-only fsck test directory (no local `test.sh`). It gives maintainers a quick explanation of what corruption was injected and what behavior the test expects.

## Risks
- Description is partial (`[snip]`) and not a full dump, so edge details of image construction are not fully captured here.
- If image data evolves without synchronized text updates, this file can become misleading.

## Study Notes
- The mismatch annotation on `foor.WvG1c1Td` is the critical semantic cue for this case.
- Timestamped inode metadata (2017-07-12 entries) indicates the image was generated from a concrete historical filesystem state.
- Because this directory lacks `test.sh`, correctness expectations are inherited from shared `check_image()` semantics.
