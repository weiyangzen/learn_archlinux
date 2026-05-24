# Research: sources/virtualization-containers/libvirt/tests/qemublocktestdata/bitmapblockcommit/snapshots-2-5

Source group: `group-029744-f4e079f3e32c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [basic-1-2](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/qemublocktestdata/bitmapblockcommit/basic-1-2)
- **Purpose:** Golden test data for merging bitmaps during block-commit from layer `1` into `2`.
- **Important symbols/config:** Repeated `block-dirty-bitmap-add` for `a,b,c,d,current` with `persistent=true`, `disabled=false`, `granularity=65536`; each followed by `block-dirty-bitmap-merge` from `libvirt-1-format:<name>` + `libvirt-2-format:libvirt-tmp-activewrite`; final `block-dirty-bitmap-remove` of temp bitmap.
- **Dependencies/integration role:** Consumed by libvirt qemu block test harness to verify exact QMP transaction shape/order for bitmap carry-forward + active-write overlay merge.
- **Risks:** Assumes target bitmaps can be created and merged in sequence; temp cleanup is mandatory to avoid stale runtime bitmap state.
- **Study notes:** Typo label `merge bitmpas` appears intentional fixture text, not JSON key semantics.

### [basic-1-3](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/qemublocktestdata/bitmapblockcommit/basic-1-3)
- **Purpose:** Same scenario as `basic-1-2`, but destination node is `libvirt-3-format`.
- **Important symbols/config:** Same add/merge/remove pattern for `a,b,c,d,current`; sources are `libvirt-1-format:<name>` plus `libvirt-3-format:libvirt-tmp-activewrite`.
- **Dependencies/integration role:** Validates logic is node-index agnostic (works for deeper commit target).
- **Risks:** Any hard-coded node assumptions in generator code would fail here.
- **Study notes:** Good pair with `basic-1-2` for differential checks: only node IDs should vary.

### [basic-2-3](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/qemublocktestdata/bitmapblockcommit/basic-2-3)
- **Purpose:** Fixture for a no-op/empty merge-bitmap case.
- **Important symbols/config:** Header `merge bitmpas:` with no JSON array content.
- **Dependencies/integration role:** Exercises parser/test-path behavior when no bitmap commands are expected.
- **Risks:** Ambiguity between “truly empty” vs malformed fixture; harness must distinguish both.
- **Study notes:** Verify calling code treats this as valid empty plan, not parse failure.

### [empty](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/qemublocktestdata/bitmapblockcommit/empty)
- **Purpose:** Minimal cleanup-only case.
- **Important symbols/config:** Single `block-dirty-bitmap-remove` for `libvirt-tmp-activewrite` on `libvirt-2-format`.
- **Dependencies/integration role:** Confirms cleanup command emission even when no merges/adds occur.
- **Risks:** If temp bitmap does not exist, behavior depends on QMP error-handling policy.
- **Study notes:** Useful baseline for negative/edge-path assertions.

### [snapshots-1-2](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/qemublocktestdata/bitmapblockcommit/snapshots-1-2)
- **Purpose:** Snapshot-chain merge from `1` to `2` with active-write consolidation.
- **Important symbols/config:** Adds only `current`; merges `current,c,b,a,d` from `libvirt-1-format:<name>` + `libvirt-2-format:libvirt-tmp-activewrite`; removes temp bitmap.
- **Dependencies/integration role:** Shows mixed behavior where some targets are assumed pre-existing (no add for `a-d`).
- **Risks:** Merge into missing target would fail if pre-existence assumptions drift.
- **Study notes:** Non-alphabetical merge order (`c,b,a,d`) may be intentional deterministic ordering from upstream logic.

### [snapshots-1-3](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/qemublocktestdata/bitmapblockcommit/snapshots-1-3)
- **Purpose:** Merge into `libvirt-3-format` across deeper snapshot history.
- **Important symbols/config:** Adds `current` and `d`; `c,b,a,d` merges include `libvirt-1-format`, `libvirt-2-format`, and temp activewrite on `libvirt-3-format`; temp removed at end.
- **Dependencies/integration role:** Validates multi-source bitmap union across multiple backing nodes.
- **Risks:** Source-list completeness is bitmap-specific; missing one predecessor source can under-report dirty extents.
- **Study notes:** `d` explicitly added while `a/b/c` are not, indicating per-bitmap existence matrix on destination.

### [snapshots-1-4](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/qemublocktestdata/bitmapblockcommit/snapshots-1-4)
- **Purpose:** Same class of merge for destination `libvirt-4-format`.
- **Important symbols/config:** Adds `current,c,b,d`; `a` merged without add. Source lists vary: `c/b` use nodes `1,2,3`; `a` uses `1,2,3`; `d` uses `1,2` (no `3`); each also includes temp activewrite on `4`; temp removed.
- **Dependencies/integration role:** Encodes sparse per-bitmap ancestry across snapshot chain.
- **Risks:** Inconsistent ancestry per bitmap is easy regression point in generator logic.
- **Study notes:** Compare with `snapshots-1-3`/`1-5` to infer expected source-selection rules.

### [snapshots-1-5](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/qemublocktestdata/bitmapblockcommit/snapshots-1-5)
- **Purpose:** Merge into `libvirt-5-format` with longer chain depth.
- **Important symbols/config:** Adds `current,c,b,d`; `a` merged without add. `a` sources `1,2,3,4` + temp; `b/c` sources `1,2,3` + temp; `d` sources `1,2` + temp; temp removed.
- **Dependencies/integration role:** Tests bitmap ancestry fan-in growth with chain depth.
- **Risks:** Ordering or omission in long source arrays can silently alter incremental backup correctness.
- **Study notes:** Strong case for table-driven validation of expected source lists per bitmap.

### [snapshots-2-3](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/qemublocktestdata/bitmapblockcommit/snapshots-2-3)
- **Purpose:** Snapshot merge from `2` to `3` without activewrite-temp handling.
- **Important symbols/config:** Adds only `d`; merges `d,a,b,c` each from `libvirt-2-format` only.
- **Dependencies/integration role:** Represents a simpler carry-forward mode (single-source merge per bitmap).
- **Risks:** Missing temp bitmap merge may be correct by scenario, but fragile if scenario assumptions change.
- **Study notes:** Useful contrast against `1-*` files where temp bitmap is always folded then removed.

### [snapshots-2-4](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/qemublocktestdata/bitmapblockcommit/snapshots-2-4)
- **Purpose:** Merge from `2` toward `4` with intermediate `3` contributions.
- **Important symbols/config:** Adds `d,b,c`; `a` merged without add. `a/b/c` source lists include nodes `2` and `3`; `d` from `2` only.
- **Dependencies/integration role:** Validates selective multi-source merge across non-root snapshot segments.
- **Risks:** Per-bitmap divergence (`d` single-source while others multi-source) requires precise metadata tracking.
- **Study notes:** This fixture helps detect bugs where code incorrectly assumes uniform source count for all bitmaps.

### [snapshots-2-5](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/qemublocktestdata/bitmapblockcommit/snapshots-2-5)
- **Purpose:** Same pattern as `2-4`, deeper target node `5`.
- **Important symbols/config:** Adds `d,b,c`; merges `a` from `2,3,4`, `b/c` from `2,3`, `d` from `2`.
- **Dependencies/integration role:** Extends selective ancestry checks to longer chain.
- **Risks:** Incorrect chain traversal depth could over-merge or under-merge for `a`.
- **Study notes:** Pair with `2-4` to confirm incremental source expansion behavior.

### [snapshots-3-4](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/qemublocktestdata/bitmapblockcommit/snapshots-3-4)
- **Purpose:** Merge from `3` to `4` in late-chain segment.
- **Important symbols/config:** Adds `c,b`; merges `c,b,a` from `libvirt-3-format` only; no temp cleanup command present.
- **Dependencies/integration role:** Exercises single-predecessor merge where destination may already hold some targets (`a`).
- **Risks:** Absence of remove step indicates scenario-dependent temp usage; harness must not enforce unconditional cleanup.
- **Study notes:** Minimal single-source fixture for verifying add-vs-merge decision logic.

### [snapshots-3-5](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/qemublocktestdata/bitmapblockcommit/snapshots-3-5)
- **Purpose:** Merge from `3` into `5` with optional `4` contribution.
- **Important symbols/config:** Adds `c,b`; merges `c/b` from `3`; merges `a` from `3` and `4`.
- **Dependencies/integration role:** Validates that bitmap `a` can aggregate from multiple recent layers while others remain single-source.
- **Risks:** Bitmap-specific fan-in again makes generic merge loops error-prone.
- **Study notes:** Good candidate for assertions on exact source-node set equality, not just command count.

### [snapshots-4-5](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/qemublocktestdata/bitmapblockcommit/snapshots-4-5)
- **Purpose:** Smallest non-empty merge in this group.
- **Important symbols/config:** One `block-dirty-bitmap-merge` for target `a` on `libvirt-5-format` from `libvirt-4-format:a`; no add/remove operations.
- **Dependencies/integration role:** Edge fixture for “merge-only, single bitmap, single source” path.
- **Risks:** Fails if destination `a` bitmap is absent; fixture implicitly depends on prior state setup.
- **Study notes:** Useful sanity check for command generator not emitting unnecessary adds/removes in simple carry-forward.

