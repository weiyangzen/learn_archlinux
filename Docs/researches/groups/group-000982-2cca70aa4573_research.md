# Group Research Trace: group-000982-2cca70aa4573

## Scope Summary
This group covers one fsck test directory in `btrfs-progs` containing a lowmem repair marker and two compressed test fixture images for bad inode scenarios. The directory is consumed by the generic `fsck-tests.sh` Type-1 image workflow (`check_all_images`/`check_image`) and lowmem-repair gating in `tests/common.local`.

## Group-Level Observations
- `.lowmem_repairable` is a control beacon (name-only semantics) enabling lowmem repair execution for this case.
- Both `.img.xz` files are tiny, single-stream XZ artifacts (each expands to 3072 bytes), indicating intentionally minimal crafted fixtures.
- No local generation script is present in this directory; provenance is primarily filename taxonomy + hash + harness conventions.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/043-bad-inode-generation/.lowmem_repairable_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/043-bad-inode-generation/bad_inode_geneartion.img.xz_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/tests/fsck-tests/043-bad-inode-generation/bad_inode_transid.img.xz_research.md`

## Manifest Coverage Check
- `sources/base-system/btrfs-progs/tests/fsck-tests/043-bad-inode-generation/.lowmem_repairable` -> covered
- `sources/base-system/btrfs-progs/tests/fsck-tests/043-bad-inode-generation/bad_inode_geneartion.img.xz` -> covered
- `sources/base-system/btrfs-progs/tests/fsck-tests/043-bad-inode-generation/bad_inode_transid.img.xz` -> covered
