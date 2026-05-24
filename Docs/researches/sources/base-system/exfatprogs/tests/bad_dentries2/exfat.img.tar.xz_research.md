# Research: sources/base-system/exfatprogs/tests/bad_dentries2/exfat.img.tar.xz

Source group: `group-002032-a922e8a182c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/exfatprogs/tests/bad_dentries2/exfat.img.tar.xz`

**Purpose**
- Binary test fixture for `exfatprogs` fsck tests; provides a prebuilt corrupted ExFAT image variant (`bad_dentries2`) used by the generic test harness.
- Intended to validate corruption detection + repair behavior, then post-repair cleanliness.

**Important symbols / configuration**
- Archive type: XZ (`CRC64`), single member: `exfat.img`.
- Compressed size: `9724 B`; uncompressed payload inside tar: `exfat.img` at `5,242,880` bytes (5 MiB).
- Observable filesystem signature in image header: `EXFAT` (boot-sector magic).
- Artifact hash (for reproducibility checks):
  - tar.xz: `9b4d245c6ad13940b421f8ac700540d5a8d17a517324521c59bb3a7ce6786aa1`
  - extracted image: `e4c97d72153372d9bc39ef8aa6f38af954326f72e0d0709f3e651c3647d019c2`

**Dependencies**
- Consumed by `sources/base-system/exfatprogs/tests/test_fsck.sh` which:
  - extracts `exfat.img` from `${TESTCASE}/exfat.img.tar.xz`,
  - runs `fsck.exfat` (detection: expects `ERROR:`/`corrupted` text),
  - runs repair (`-y -s`),
  - re-runs fsck expecting clean exit.

**Integration role**
- Works as a data-only input in the table-driven test pattern (`find . -name exfat.img.tar.xz`).
- `bad_dentries2` naming implies a second scenario in the “bad directory entries” family; distinction from `bad_dentries` is by fixture content, not harness logic.

**Risks**
- Opaque binary fixture: corruption semantics are not self-describing; behavior coupling is implicit and can be hard to audit.
- Output-string coupling in harness (`grep "ERROR:\|corrupted"`) may create false negatives if fsck messaging changes.
- Large compression ratio (highly compressible image) is normal for sparse/structured test disks, but accidental regeneration can silently alter coverage unless hashes are tracked.

**Study notes**
- This file cannot reveal *which exact directory-entry invariants* are broken without deeper binary parsing or running fsck with verbose diagnostics.
- Practical follow-up for deeper research: compare fsck logs between `bad_dentries` and `bad_dentries2`, and diff repaired images to map the precise intended fault model.

