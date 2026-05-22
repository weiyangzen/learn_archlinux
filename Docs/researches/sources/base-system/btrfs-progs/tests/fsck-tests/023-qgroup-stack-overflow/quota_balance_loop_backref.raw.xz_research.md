# Research: `sources/base-system/btrfs-progs/tests/fsck-tests/023-qgroup-stack-overflow/quota_balance_loop_backref.raw.xz`

## Purpose
Compressed Btrfs filesystem test image used by fsck test case `023-qgroup-stack-overflow` to reproduce a historical stack-overflow bug in qgroup verification when relocation-tree backrefs are involved.

## Important Symbols / Config
- File format: `XZ compressed data` with `CRC64` integrity check.
- Compressed size: `55,708 bytes` (`54.4 KiB` reported by `xz -l`).
- Uncompressed payload: `256.0 MiB` raw image.
- Filename semantics: `quota_balance_loop_backref` indicates qgroup + balance/reloc backref scenario.

## Dependencies
- Consumed by test harness script `test.sh` in the same directory through `check_all_images`.
- Requires `btrfs-progs` checker (`btrfs check`) to interpret the filesystem image.
- Requires `xz` support in the broader test framework/tooling for image handling.

## Integration Role
This is the test fixture artifact for `btrfs-progs/tests/fsck-tests`. The harness iterates images in the case directory and executes `btrfs check` against each, so this image is the core reproducer input validating the regression fix.

## Risks
- Binary fixture is opaque to casual review; corruption or accidental regeneration could silently change bug coverage.
- Extreme compression ratio (`~0.000`) implies sparse/structured test data; tooling that mishandles sparse extraction could invalidate the scenario.
- If test framework image-discovery conventions change, this file may be skipped without direct script edits.

## Study Notes
- Provenance observed from local metadata: regular file, timestamp aligned with repository import.
- `xz -l` confirms single-stream archive and expected 256 MiB logical image, matching a deliberately crafted fs stress fixture rather than random sample data.
- Best interpreted together with `test.sh` comments referencing the qgroup stack-overflow fix in tree relocation handling.
