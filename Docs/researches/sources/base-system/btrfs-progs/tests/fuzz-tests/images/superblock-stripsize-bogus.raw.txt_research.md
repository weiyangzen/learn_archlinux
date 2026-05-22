# Research: superblock-stripsize-bogus.raw.txt

## Purpose
Capture kernel warning trace associated with a crafted image carrying bogus superblock stripe size semantics.

## Important Symbols / Config
- Runtime log shows warning in `btrfs_tree_lock` at `fs/btrfs/locking.c:251` on kernel `4.6.0-rc5`.
- Trace path includes rename/unlink workflow: `btrfs_search_slot -> btrfs_del_inode_ref -> btrfs_rename2`.
- Log indicates tainted kernel (`W`) and warning-level corruption handling rather than immediate panic.
- Footer marks that an upstream fix patch exists (not included inline in this file).

## Dependencies
- Btrfs locking/tree update path in kernel.
- Companion crafted image: `superblock-stripsize-bogus.raw.xz`.

## Integration Role
- Provides expected kernel-warning signature for this fuzz image family.
- Serves as provenance for a superblock/system-chunk consistency regression.

## Risks
- Warning implies metadata invariant breach during tree locking/update operations.
- Could mask deeper corruption if only warning is emitted without hard reject.

## Study Notes
- Compared to BUG/SIGFPE reports, this is a softer failure signal but still valuable for regression guarding.
- Pair with other superblock/system-array malformed cases for holistic superblock validation tests.
