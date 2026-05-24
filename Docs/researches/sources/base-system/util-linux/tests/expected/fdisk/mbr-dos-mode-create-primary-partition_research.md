# Research: sources/base-system/util-linux/tests/expected/fdisk/mbr-dos-mode-create-primary-partition

Source group: `group-009323-72ea09cd43c3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/tests/expected/fdisk/align-512-4K`
- **Purpose:** Golden output for creating DOS primary/extended/logical partitions on 512e (512 logical / 4K physical) media.
- **Important symbols/config:** `Sector size ... 512 / 4096`, `I/O size minimum 4096`, default starts at 2048, final `Alignment offsets:` all `0`.
- **Dependencies/integration role:** Consumed by fdisk test harness comparing interactive transcript + final table + alignment checks.
- **Risks/study notes:** Very prompt-string sensitive; validates alignment logic across extended/logical chain, not just primary partitions.

### `sources/base-system/util-linux/tests/expected/fdisk/align-512-4K-63`
- **Purpose:** Verifies aligned partitioning when device reports non-zero alignment offset.
- **Important symbols/config:** `Alignment offset: 3584 bytes`; first partition starts at sector `7`; still ends with all zero per-partition alignment offsets.
- **Dependencies/integration role:** Exercises fdisk start-sector heuristics under offset topology.
- **Risks/study notes:** Easy regression area: human-visible odd starts (7, 20487, …) are expected, not failures.

### `sources/base-system/util-linux/tests/expected/fdisk/align-512-4K-md`
- **Purpose:** Two-part scenario: normal 4K-physical disk alignment, then MD-like topology with large minimum I/O.
- **Important symbols/config:** In MD part, `I/O size (minimum): 65536`, disk shrinks to `97792` sectors; both partitions report alignment offset `0`.
- **Dependencies/integration role:** Validates fdisk behavior against RAID/MD topology hints.
- **Risks/study notes:** Mixed transcript in one file means parser/test harness must handle two sessions and two alignment blocks.

### `sources/base-system/util-linux/tests/expected/fdisk/align-512-512`
- **Purpose:** Baseline alignment expectations for pure 512/512 geometry.
- **Important symbols/config:** `Sector size ... 512 / 512`, same partition layout pattern as 4K tests.
- **Dependencies/integration role:** Control case to compare with 4K-topology variants.
- **Risks/study notes:** File ends mid-session prompt; expected output intentionally incomplete compared with other alignment files.

### `sources/base-system/util-linux/tests/expected/fdisk/align-512-512-topology`
- **Purpose:** 512/512 device with topology fields present (e.g., model), ensuring topology metadata does not alter layout/alignment.
- **Important symbols/config:** `Disk model: scsi_debug`, alignment offsets all `0`.
- **Dependencies/integration role:** Cross-checks topology-reporting path against non-topology baseline.
- **Risks/study notes:** Near-duplicate of `align-512-512`; drift between the pair can hide unintended behavior change.

### `sources/base-system/util-linux/tests/expected/fdisk/bsd_0_64.BE`
- **Purpose:** End-to-end nested BSD disklabel-in-MBR test, big-endian encoding, label at sector 0 offset 64.
- **Important symbols/config:** `BSD_LABELSECTOR=0`, `BSD_LABELOFFSET=64`, `BYTE_ORDER=BE`; BSD magic appears as `82 56 45 57`; type change to `a5` FreeBSD.
- **Dependencies/integration role:** Validates fdisk nested BSD editor, byte-level on-disk serialization, and slice listing/type menu.
- **Risks/study notes:** Highly brittle hex dump assertions; also validates “entries not in disk order” diagnostic and menu text stability.

### `sources/base-system/util-linux/tests/expected/fdisk/bsd_0_64.LE`
- **Purpose:** Same BSD-in-MBR workflow as above, little-endian variant.
- **Important symbols/config:** `BYTE_ORDER=LE`; magic reversed (`57 45 56 82`); same slice operations and nested label listings.
- **Dependencies/integration role:** Ensures endianness-dependent serializer/parser correctness.
- **Risks/study notes:** BE/LE pair should be compared together; a fix in one path can silently break the other.

### `sources/base-system/util-linux/tests/expected/fdisk/bsd_0_64_alpha.LE`
- **Purpose:** Little-endian BSD label test with alpha-specific variant data/menu behavior.
- **Important symbols/config:** `BSD_EXTRA=_alpha`; additional trailing bytes around `0x002001f0`; final type list shows code `08 ext2` (not `MS-DOS`).
- **Dependencies/integration role:** Covers architecture-specific BSD label semantics.
- **Risks/study notes:** Platform-specific expectations are easy to regress if type-name tables are unified incorrectly.

### `sources/base-system/util-linux/tests/expected/fdisk/bsd_1_0.BE`
- **Purpose:** Big-endian BSD label placement at sector 1, offset 0.
- **Important symbols/config:** `BSD_LABELSECTOR=1`, `BSD_LABELOFFSET=0`, `BYTE_ORDER=BE`; BSD structures begin at `0x00200200`.
- **Dependencies/integration role:** Verifies alternate label placement logic in nested BSD editing.
- **Risks/study notes:** Placement arithmetic (sector+offset) is the key regression point, independent of partition content.

### `sources/base-system/util-linux/tests/expected/fdisk/bsd_1_0.LE`
- **Purpose:** Little-endian counterpart of sector-1 BSD label test.
- **Important symbols/config:** `BYTE_ORDER=LE`; magic and fields in LE; same nested editor flow and slice manipulations.
- **Dependencies/integration role:** Completes matrix: placement × endianness.
- **Risks/study notes:** Output parity with BE except encoding; mismatched hex but same semantic layout should be expected.

### `sources/base-system/util-linux/tests/expected/fdisk/gpt`
- **Purpose:** Placeholder expected output for GPT-related run producing no captured stdout.
- **Important symbols/config:** Empty file.
- **Dependencies/integration role:** Used to assert silence/redirected output behavior.
- **Risks/study notes:** Weak oracle; empty expectations can mask missing execution if harness does not verify side effects separately.

### `sources/base-system/util-linux/tests/expected/fdisk/gpt-change-type-by-number`
- **Purpose:** Verifies GPT partition type mutation via numeric code interface.
- **Important symbols/config:** 8 partitions, first `EFI System`, others Linux FS.
- **Dependencies/integration role:** Confirms type-mapping path and stable table formatting.
- **Risks/study notes:** Output here does not show dramatic type diversity; complementary tests needed to prove specific type switch.

### `sources/base-system/util-linux/tests/expected/fdisk/gpt-change-type-by-uuid`
- **Purpose:** Verifies GPT type change by UUID.
- **Important symbols/config:** Partition 5 shown as `Linux swap` while neighbors remain Linux filesystem.
- **Dependencies/integration role:** Checks UUID parser + type-name resolver.
- **Risks/study notes:** Human-readable type names can change upstream; tests can fail on nomenclature-only updates.

### `sources/base-system/util-linux/tests/expected/fdisk/gpt-corrupt-backup-table`
- **Purpose:** Ensures fdisk can list partitions when backup GPT table was previously corrupted/repaired.
- **Important symbols/config:** Final layout matches healthy 8-partition table including swap at #5.
- **Dependencies/integration role:** Post-repair validation fixture for GPT resilience logic.
- **Risks/study notes:** Since only final layout is asserted, warning-message behavior likely checked elsewhere.

### `sources/base-system/util-linux/tests/expected/fdisk/gpt-corrupt-primary-table`
- **Purpose:** Same resilience check for primary-table corruption scenario.
- **Important symbols/config:** Final listing equals expected canonical 8-partition state.
- **Dependencies/integration role:** Complements backup-table corruption case.
- **Risks/study notes:** Symmetry between primary/backup corruption tests helps catch asymmetric repair bugs.

### `sources/base-system/util-linux/tests/expected/fdisk/gpt-create-again-partition`
- **Purpose:** Validates idempotent “create again” behavior in GPT workflows.
- **Important symbols/config:** Canonical 8-partition layout with partition 5 as swap.
- **Dependencies/integration role:** Guards against duplicate/overlapping entry creation when rerunning commands.
- **Risks/study notes:** Name suggests recreation path; output-only view does not expose intermediate conflict handling.

### `sources/base-system/util-linux/tests/expected/fdisk/gpt-create-partitions`
- **Purpose:** Placeholder for GPT partition creation test with no expected stdout captured.
- **Important symbols/config:** Empty file.
- **Dependencies/integration role:** Likely paired with other checks (image hash/secondary output channel).
- **Risks/study notes:** Empty fixtures need strong harness-side validation to avoid false positives.

### `sources/base-system/util-linux/tests/expected/fdisk/gpt-delete-partition`
- **Purpose:** Verifies GPT deletion of one entry.
- **Important symbols/config:** Partition `2` absent; others remain contiguous by numbering gaps allowed.
- **Dependencies/integration role:** Asserts delete operation updates table without renumbering survivors.
- **Risks/study notes:** Consumers must tolerate non-consecutive partition numbers.

### `sources/base-system/util-linux/tests/expected/fdisk/gpt-empty-pt`
- **Purpose:** Confirms creation of empty GPT label on fresh image.
- **Important symbols/config:** “Initialize empty image”, “Create new GPT partition table”, then metadata-only layout.
- **Dependencies/integration role:** Baseline for subsequent GPT mutation tests.
- **Risks/study notes:** Core check is label presence, not partition content.

### `sources/base-system/util-linux/tests/expected/fdisk/gpt-resize`
- **Purpose:** End-to-end GPT resize after underlying device expansion.
- **Important symbols/config:** Shows initial 10 MiB disk, later 20 MiB; creates `p2` after correction; includes explicit “fixing after resize” session.
- **Dependencies/integration role:** Tests PMBR/GPT end-of-disk relocation and new-partition creation post-resize.
- **Risks/study notes:** Interleaves scripted + interactive output; parsers must handle both.

### `sources/base-system/util-linux/tests/expected/fdisk/gpt-resize.err`
- **Purpose:** Expected stderr diagnostics during GPT resize repair.
- **Important symbols/config:** `PMBR size mismatch` and `backup GPT table is not on the end of the device`.
- **Dependencies/integration role:** Confirms warnings are emitted before write-based fix.
- **Risks/study notes:** Exact wording is fragile across util-linux versions.

### `sources/base-system/util-linux/tests/expected/fdisk/id`
- **Purpose:** Baseline disk-identifier test setup.
- **Important symbols/config:** Only “Initialize empty image”.
- **Dependencies/integration role:** Starting point for MBR ID creation variants.
- **Risks/study notes:** Minimal oracle; needs companion files to assert actual ID behavior.

### `sources/base-system/util-linux/tests/expected/fdisk/id-create-mbr-with-id-0x1`
- **Purpose:** Verifies explicit MBR disk signature assignment.
- **Important symbols/config:** `Disk identifier: 0x00000001`.
- **Dependencies/integration role:** Confirms `fdisk` accepts and prints chosen MBR ID.
- **Risks/study notes:** Formatting (hex width/prefix) is part of contract.

### `sources/base-system/util-linux/tests/expected/fdisk/id-create-mbr-with-id-0x1.sparc`
- **Purpose:** Architecture-specific expected output for same ID test on sparc.
- **Important symbols/config:** Empty expectation.
- **Dependencies/integration role:** Signals behavior differs or output suppressed on sparc path.
- **Risks/study notes:** Empty sparc fixtures can hide accidental behavior changes if no alternate assertion exists.

### `sources/base-system/util-linux/tests/expected/fdisk/id-create-mbr-with-id-0x2`
- **Purpose:** Second explicit disk signature value check.
- **Important symbols/config:** `Disk identifier: 0x00000002`.
- **Dependencies/integration role:** Ensures non-default ID propagation across write/read.
- **Risks/study notes:** Together with `0x1` guards against hardcoded output.

### `sources/base-system/util-linux/tests/expected/fdisk/id-create-mbr-with-id-0x2.sparc`
- **Purpose:** Sparc variant for ID `0x2` case.
- **Important symbols/config:** Empty expectation.
- **Dependencies/integration role:** Platform branch placeholder.
- **Risks/study notes:** Same caveat as other empty sparc fixtures.

### `sources/base-system/util-linux/tests/expected/fdisk/id.sparc`
- **Purpose:** Sparc baseline for ID tests.
- **Important symbols/config:** “Initialize empty image”.
- **Dependencies/integration role:** Provides architecture-specific starting transcript.
- **Risks/study notes:** No direct ID assertion in this file.

### `sources/base-system/util-linux/tests/expected/fdisk/mbr-dos-mode`
- **Purpose:** Placeholder for DOS-compat mode test umbrella.
- **Important symbols/config:** Empty file.
- **Dependencies/integration role:** Likely orchestrator marker with subtests in sibling files.
- **Risks/study notes:** Should not be treated as standalone behavior proof.

### `sources/base-system/util-linux/tests/expected/fdisk/mbr-dos-mode-create-another-log-par`
- **Purpose:** DOS mode logical-partition recreation/addition scenario.
- **Important symbols/config:** MD5 image digest + CHS/cylinder output; logical partitions `5` and `6` present out of order.
- **Dependencies/integration role:** Verifies DOS-mode geometry rules and EBR chaining behavior.
- **Risks/study notes:** “entries not in disk order” is expected and meaningful assertion.

### `sources/base-system/util-linux/tests/expected/fdisk/mbr-dos-mode-create-extended-par`
- **Purpose:** Creates initial primary + extended partition in DOS mode.
- **Important symbols/config:** Digest line plus CHS-centric layout with partition `2` type `5`.
- **Dependencies/integration role:** Foundation state for logical-partition DOS-mode tests.
- **Risks/study notes:** Cylinder math and CHS rendering are key compatibility checks.

### `sources/base-system/util-linux/tests/expected/fdisk/mbr-dos-mode-create-logical-par`
- **Purpose:** Creates multiple logical partitions under DOS-mode extended container.
- **Important symbols/config:** Partitions `5..8`, fixed cylinder spans, MD5 digest.
- **Dependencies/integration role:** Tests sequential logical allocation under DOS semantics.
- **Risks/study notes:** CHS rounding behavior can change with geometry assumptions.

### `sources/base-system/util-linux/tests/expected/fdisk/mbr-dos-mode-create-primary-partition`
- **Purpose:** DOS-mode single primary creation baseline.
- **Important symbols/config:** One Linux primary, CHS endpoints, MD5 digest.
- **Dependencies/integration role:** Base artifact for delete/recreate/type/bootflag tests.
- **Risks/study notes:** Digest implicitly validates on-disk bytes beyond printed table.

### `sources/base-system/util-linux/tests/expected/fdisk/mbr-dos-mode-delete-extended-par`
- **Purpose:** Delete extended partition tree in DOS mode.
- **Important symbols/config:** Resulting layout has no partitions; digest updated.
- **Dependencies/integration role:** Ensures delete cascades through logical chain.
- **Risks/study notes:** High risk for stale EBR remnants not visible in table-only output.

### `sources/base-system/util-linux/tests/expected/fdisk/mbr-dos-mode-delete-logical-par`
- **Purpose:** Delete selected logical partitions while keeping others.
- **Important symbols/config:** Surviving logical partition `5` remains; partition `6` removed.
- **Dependencies/integration role:** Validates EBR relinking after deletion.
- **Risks/study notes:** Gaps in logical numbering are acceptable and expected.

### `sources/base-system/util-linux/tests/expected/fdisk/mbr-dos-mode-delete-primary-par`
- **Purpose:** Delete primary partition while preserving extended/logical structures.
- **Important symbols/config:** Primary `1` removed; `2`, `5`, `6` remain; out-of-order warning.
- **Dependencies/integration role:** Tests non-destructive primary deletion semantics.
- **Risks/study notes:** Ordering warnings can reveal subtle table-index side effects.

### `sources/base-system/util-linux/tests/expected/fdisk/mbr-dos-mode-empty-pt`
- **Purpose:** DOS-mode empty-table creation with hash checkpoints.
- **Important symbols/config:** Two MD5 digests before layout; metadata-only partition table.
- **Dependencies/integration role:** Confirms deterministic image transitions for init path.
- **Risks/study notes:** Multiple hashes imply multi-step operation; harness must compare both.

### `sources/base-system/util-linux/tests/expected/fdisk/mbr-dos-mode-re-create-primary-par`
- **Purpose:** Recreate deleted primary and verify deterministic result.
- **Important symbols/config:** Same digest/layout as initial create-primary fixture.
- **Dependencies/integration role:** Regression guard for idempotent create/delete/create cycles.
- **Risks/study notes:** Strongly tied to byte-identical output; even harmless metadata shifts fail test.

### `sources/base-system/util-linux/tests/expected/fdisk/mbr-dos-mode-set-partition-type`
- **Purpose:** Change partition type code in DOS mode.
- **Important symbols/config:** Partition `1` type becomes `bf Solaris`.
- **Dependencies/integration role:** Validates type-code editor and name mapping.
- **Risks/study notes:** Name mapping table changes can break tests without functional regression.

### `sources/base-system/util-linux/tests/expected/fdisk/mbr-dos-mode-set-primary-par-active`
- **Purpose:** Sets bootable/active flag on primary partition.
- **Important symbols/config:** `Boot` column `*`, `Attrs` includes `80`.
- **Dependencies/integration role:** Confirms MBR boot flag bit mutation and display.
- **Risks/study notes:** Must preserve other fields while toggling one status byte.

### `sources/base-system/util-linux/tests/expected/fdisk/mbr-logical-ebr-gap`
- **Purpose:** Edge-case test for large gap/odd placement in EBR logical chain.
- **Important symbols/config:** Extended covers almost whole disk; logical `5` early, logical `6` at very last sector.
- **Dependencies/integration role:** Exercises parser/writer tolerance for non-contiguous logical layout.
- **Risks/study notes:** Potential off-by-one/end-of-disk bugs; CHS values look unusual but intentional.

### `sources/base-system/util-linux/tests/expected/fdisk/mbr-nondos-mode-1nd-primary-delete`
- **Purpose:** Non-DOS mode deletion of first primary in a populated table.
- **Important symbols/config:** Remaining primary is `3` (extended) plus logical `5`,`6`; out-of-order warning.
- **Dependencies/integration role:** Validates non-DOS defaults and deletion behavior.
- **Risks/study notes:** Filename typo (`1nd`) is legacy; do not “fix” without checking harness references.

### `sources/base-system/util-linux/tests/expected/fdisk/mbr-nondos-mode-1st-active`
- **Purpose:** Set first primary active in non-DOS mode.
- **Important symbols/config:** Boot flag `*` and attr `80` on partition `1`.
- **Dependencies/integration role:** Mirrors DOS-mode active-flag test under different mode settings.
- **Risks/study notes:** Confirms mode does not block boot-flag operation.

### `sources/base-system/util-linux/tests/expected/fdisk/mbr-nondos-mode-1st-primary`
- **Purpose:** Create first primary partition in non-DOS mode baseline.
- **Important symbols/config:** Partition `1` from sector `2048` to `8191`, type `83`.
- **Dependencies/integration role:** Seed state for subsequent non-DOS scenarios.
- **Risks/study notes:** Used as reproducibility anchor (same hash appears in recreate case).

### `sources/base-system/util-linux/tests/expected/fdisk/mbr-nondos-mode-1st-primary-delete`
- **Purpose:** Delete first primary while leaving others intact.
- **Important symbols/config:** Partitions `2`, `3`, `5`, `6` remain; ordering warning persists.
- **Dependencies/integration role:** Tests selective deletion in richer table.
- **Risks/study notes:** Must preserve logical chain integrity after primary removal.

### `sources/base-system/util-linux/tests/expected/fdisk/mbr-nondos-mode-1st-primary-recreate`
- **Purpose:** Recreate first primary after deletion.
- **Important symbols/config:** Matches baseline first-primary layout/hash.
- **Dependencies/integration role:** Checks deterministic recovery path.
- **Risks/study notes:** Any geometry default change will surface here quickly.

### `sources/base-system/util-linux/tests/expected/fdisk/mbr-nondos-mode-2nd-primary`
- **Purpose:** Add second primary in non-DOS mode.
- **Important symbols/config:** Two primaries with contiguous ranges (`2048-8191`, `8192-12287`).
- **Dependencies/integration role:** Verifies primary numbering and placement defaults.
- **Risks/study notes:** Serves as precondition for extended/logical tests.

### `sources/base-system/util-linux/tests/expected/fdisk/mbr-nondos-mode-empty-pt`
- **Purpose:** Initialize blank non-DOS-mode image then create DOS label.
- **Important symbols/config:** Two hashes: pre-label and post-label image states.
- **Dependencies/integration role:** Establishes deterministic empty-table baseline.
- **Risks/study notes:** Important for catching accidental metadata drift in label creation path.

### `sources/base-system/util-linux/tests/expected/fdisk/mbr-nondos-mode-extended`
- **Purpose:** Create extended partition after two primaries.
- **Important symbols/config:** Partition `3` type `5` spans rest of disk.
- **Dependencies/integration role:** Base state for logical partition create/delete tests.
- **Risks/study notes:** Extended boundary math is critical for later logical placement.

### `sources/base-system/util-linux/tests/expected/fdisk/mbr-nondos-mode-extended-delete`
- **Purpose:** Delete extended partition chain completely.
- **Important symbols/config:** Final layout metadata-only (no partitions).
- **Dependencies/integration role:** Confirms cascade removal of logicals with container.
- **Risks/study notes:** Similar to DOS-mode delete-extended but in non-DOS defaults.

### `sources/base-system/util-linux/tests/expected/fdisk/mbr-nondos-mode-first-sector-at-end`
- **Purpose:** Edge case where first partition starts near device end, second added at beginning.
- **Important symbols/config:** Partition `1` start `20000`; later `2` start `2048`; out-of-order warning.
- **Dependencies/integration role:** Tests free-space scanning independent of partition-number order.
- **Risks/study notes:** Off-by-one and ordering bugs likely here.

### `sources/base-system/util-linux/tests/expected/fdisk/mbr-nondos-mode-logical`
- **Purpose:** Create full logical chain (`5..8`) within extended partition.
- **Important symbols/config:** Fixed 4096-sector logical slices; complete table includes primaries and extended.
- **Dependencies/integration role:** Canonical non-DOS logical allocation behavior.
- **Risks/study notes:** Validates both LBA and CHS reporting for many entries.

### `sources/base-system/util-linux/tests/expected/fdisk/mbr-nondos-mode-logical-delete`
- **Purpose:** Delete logical partitions and keep selected survivor(s).
- **Important symbols/config:** Only logical `5` remains under extended partition.
- **Dependencies/integration role:** Tests EBR chain compaction/cleanup.
- **Risks/study notes:** Must ensure deleted logical references do not persist invisibly.

### `sources/base-system/util-linux/tests/expected/fdisk/mbr-nondos-mode-logical-recreate`
- **Purpose:** Re-add a logical partition after deletions.
- **Important symbols/config:** Logical `6` reappears before `5` in disk order; warning shown.
- **Dependencies/integration role:** Covers logical recreation with non-sorted entry tables.
- **Risks/study notes:** Distinguishes table-entry order from on-disk LBA order.

### `sources/base-system/util-linux/tests/expected/fdisk/mbr-sort`
- **Purpose:** Placeholder for MBR sort test suite root.
- **Important symbols/config:** Empty file.
- **Dependencies/integration role:** Companion marker for `mbr-sort-*` scenario outputs.
- **Risks/study notes:** No standalone assertions.

### `sources/base-system/util-linux/tests/expected/fdisk/mbr-sort-create-logical-partitions`
- **Purpose:** Creates intentionally unsorted primary/logical entries.
- **Important symbols/config:** Mixed start LBAs (e.g., partition 1 starts after 2); explicit out-of-order warning.
- **Dependencies/integration role:** Input state for later “fix order” operation.
- **Risks/study notes:** Sorting logic must respect extended/logical relationships.

### `sources/base-system/util-linux/tests/expected/fdisk/mbr-sort-create-primary-partitions`
- **Purpose:** Unsorted primary creation baseline before logical additions.
- **Important symbols/config:** Partitions 1–3 not ordered by start sector; extended 4 present.
- **Dependencies/integration role:** Staged precondition in sort workflow.
- **Risks/study notes:** Preserving intentionally unsorted state is necessary for meaningful sort test.

### `sources/base-system/util-linux/tests/expected/fdisk/mbr-sort-empty-pt`
- **Purpose:** Empty-table baseline for sort suite.
- **Important symbols/config:** Metadata-only DOS layout.
- **Dependencies/integration role:** Initial state before unsorted insertion.
- **Risks/study notes:** Minimal but important to isolate sort behavior from init behavior.

### `sources/base-system/util-linux/tests/expected/fdisk/mbr-sort-fix-order`
- **Purpose:** Expected result after applying partition-order fix/sort.
- **Important symbols/config:** Partitions now ordered by start sector for both primary and logical entries.
- **Dependencies/integration role:** Verifies sort operation correctness.
- **Risks/study notes:** Must ensure sorting changes order only, not boundaries/types.

### `sources/base-system/util-linux/tests/expected/fdisk/oddinput`
- **Purpose:** Handles unusual input cases and empty-image listing.
- **Important symbols/config:** Shows empty image hash and legacy cylinder-based listing.
- **Dependencies/integration role:** Paired with stderr file for error-path coverage.
- **Risks/study notes:** Uses different output style (`Units: cylinders`) than most GPT tests.

### `sources/base-system/util-linux/tests/expected/fdisk/oddinput.err`
- **Purpose:** Expected stderr for invalid input file cases.
- **Important symbols/config:** `ENOENT` for nonexistent file; `EINVAL` for too-small file.
- **Dependencies/integration role:** Negative-path validation for open/size checks.
- **Risks/study notes:** Error code strings are platform/libc sensitive.

### `sources/base-system/util-linux/tests/expected/fdisk/oddinput.toosmall`
- **Purpose:** Fixture payload representing an invalid tiny disk image.
- **Important symbols/config:** Literal content: “This file is too small”.
- **Dependencies/integration role:** Used to trigger `EINVAL` path in `oddinput.err`.
- **Risks/study notes:** Content size, not text semantics, is what matters.

### `sources/base-system/util-linux/tests/expected/fdisk/resize`
- **Purpose:** GPT partition resize operations (grow to max, then shrink to small fixed sizes).
- **Important symbols/config:** Demonstrates resizing partition 1 and 2, including 4K (`8 sectors`) targets.
- **Dependencies/integration role:** Functional coverage of `fdisk` resize command semantics.
- **Risks/study notes:** Boundary-aware behavior (not overlapping next partition) is the central invariant.

### `sources/base-system/util-linux/tests/expected/fdisk/sunlabel`
- **Purpose:** Placeholder root for Sun disklabel tests.
- **Important symbols/config:** Empty file.
- **Dependencies/integration role:** Organizes sunlabel scenario outputs.
- **Risks/study notes:** No direct assertions here.

### `sources/base-system/util-linux/tests/expected/fdisk/sunlabel-create-first-partition`
- **Purpose:** Creates first partition on Sun label.
- **Important symbols/config:** `Disklabel type: sun`, geometry `1 head / 63 sectors`, partition type `83 Linux native`.
- **Dependencies/integration role:** Baseline sunlabel mutation and listing behavior.
- **Risks/study notes:** Sun-specific cylinder units and flags differ from DOS/GPT expectations.

### `sources/base-system/util-linux/tests/expected/fdisk/sunlabel-create-second-partition`
- **Purpose:** Adds second Sun partition via interactive session.
- **Important symbols/config:** First partition type/flags change to `4 SunOS usr` with `ur`; second partition is Linux native.
- **Dependencies/integration role:** Tests multi-partition updates and Sun flags handling.
- **Risks/study notes:** First-partition type mutation as side effect is subtle and important.

### `sources/base-system/util-linux/tests/expected/fdisk/sunlabel-delete-all-partitions`
- **Purpose:** Expected artifact after removing all Sun partitions.
- **Important symbols/config:** Only image digest shown.
- **Dependencies/integration role:** Likely validated primarily by hash rather than printed table.
- **Risks/study notes:** Missing layout output means digest integrity is critical.

### `sources/base-system/util-linux/tests/expected/fdisk/sunlabel-empty-sun-pt`
- **Purpose:** Initialize and display empty Sun partition table.
- **Important symbols/config:** Two hashes plus Sun label metadata (rpm, cylinders, interleave).
- **Dependencies/integration role:** Sun counterpart to empty DOS/GPT baselines.
- **Risks/study notes:** Label metadata stability matters even without partitions.

### `sources/base-system/util-linux/tests/expected/fdisk/sunlabel-set-first-par-mountable`
- **Purpose:** Set mountable flag on first Sun partition.
- **Important symbols/config:** Partition 1 flags become `ur`.
- **Dependencies/integration role:** Tests Sun flag-bit editing semantics.
- **Risks/study notes:** Flags are compact and easy to misinterpret; exact letters are assertion surface.

### `sources/base-system/util-linux/tests/expected/fdisk/sunlabel-set-first-par-readonly`
- **Purpose:** Set read-only flag on first Sun partition.
- **Important symbols/config:** Partition 1 flags become `r`.
- **Dependencies/integration role:** Complements mountable-flag test with another flag mutation.
- **Risks/study notes:** Should preserve type and geometry while toggling only flag bits.

### `sources/base-system/util-linux/tests/expected/fdisk/sunlabel-set-partition-sysid`
- **Purpose:** Set Sun partition system ID/type.
- **Important symbols/config:** Partition 1 shown as `Id 4` / `SunOS usr`, no extra flags.
- **Dependencies/integration role:** Verifies sysid/type editing path for Sun labels.
- **Risks/study notes:** Type-name mapping and flag preservation are primary regression points.

