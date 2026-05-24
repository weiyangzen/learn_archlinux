# Research: sources/base-system/dosfstools/tests/label-fat32_mkdosfs_none_xp_label1_dosfslabel_label2.label

Source group: `group-001486-aceca1f0800e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/dosfstools/tests/Makefile.am`
- **Purpose:** Automake test manifest for `dosfstools` tests; wires `.mkfs`, `.fsck`, `.label` fixtures into the harness.
- **Important symbols/config:** `TESTS`, `XFAIL_TESTS=check-huge.fsck`, `TEST_EXTENSIONS`, `*_LOG_COMPILER`, `AM_TESTS_ENVIRONMENT` (`XXD_FOUND` gate), large `dist_check_DATA` fixture list.
- **Dependencies/integration/risk:** Depends on Automake test driver and `test-mkfs`/`test-fsck`/`test-label`; highly brittle to filename drift and missing `xxd`.

### `sources/base-system/dosfstools/tests/check-bad_names.fsck`
- **Purpose:** Input FAT16 image with invalid/odd short directory names.
- **Key data:** Root entries include malformed names (` AME1`, blank name, `N>ME4`-style invalid character).
- **Integration/risk/study:** Consumed by `test-fsck`; tests name sanitization paths and recovery naming policy.

### `sources/base-system/dosfstools/tests/check-bad_names.xxd`
- **Purpose:** Expected post-`fsck.fat` image for `check-bad_names`.
- **Key data:** Invalid entries replaced with `FSCK0000000/1/2` style names while valid `NAME3.BIN` remains.
- **Integration/risk/study:** Golden output for byte-compare; validates deterministic rename behavior.

### `sources/base-system/dosfstools/tests/check-chain_to_free_cluster.fsck`
- **Purpose:** FAT16 image where a file chain points into a free cluster.
- **Key data:** FAT table has next-cluster pointer into free space; file starts at cluster 3.
- **Integration/risk/study:** Exercises cluster-chain integrity checks.

### `sources/base-system/dosfstools/tests/check-chain_to_free_cluster.xxd`
- **Purpose:** Expected repaired image for `check-chain_to_free_cluster`.
- **Key data:** Chain terminates cleanly (`EOC`) instead of continuing into free cluster.
- **Integration/risk/study:** Confirms truncation-on-corruption behavior.

### `sources/base-system/dosfstools/tests/check-chain_to_other_file.fsck`
- **Purpose:** FAT32 image with chain overlap/cross-link into clusters owned by another file.
- **Key data:** Multiple files (`TESTROOTTXT`, `TEST1`, `TEST2`) and FAT links that collide.
- **Integration/risk/study:** High-value corruption scenario; validates cross-link detection and salvage.

### `sources/base-system/dosfstools/tests/check-chain_to_other_file.xxd`
- **Purpose:** Expected repaired result for cross-linked FAT32 chains.
- **Key data:** Conflicting links are cut; recovered fragments emitted as `FSCK0000REC`/`FSCK0001REC`.
- **Integration/risk/study:** Verifies both repair and orphan recovery accounting.

### `sources/base-system/dosfstools/tests/check-chain_too_long.fsck`
- **Purpose:** FAT16 image where file cluster chain exceeds logical file length.
- **Key data:** File size metadata and FAT links disagree (extra cluster in chain).
- **Integration/risk/study:** Tests truncation of overlong chains.

### `sources/base-system/dosfstools/tests/check-chain_too_long.xxd`
- **Purpose:** Expected fixed output for overlong-chain case.
- **Key data:** FAT shortened to end-of-chain at valid point; trailing cluster released.
- **Integration/risk/study:** Confirms non-destructive trim behavior.

### `sources/base-system/dosfstools/tests/check-circular_chain.fsck`
- **Purpose:** FAT16 image with circular cluster chain.
- **Key data:** FAT links form a loop (cycle).
- **Integration/risk/study:** Exercises loop detection in chain traversal.

### `sources/base-system/dosfstools/tests/check-circular_chain.xxd`
- **Purpose:** Expected repaired image for circular chain.
- **Key data:** Loop broken; extra data moved to `FSCK0000REC`; original file shortened.
- **Integration/risk/study:** Confirms deterministic recovery path for cycles.

### `sources/base-system/dosfstools/tests/check-dot_entries.fsck`
- **Purpose:** FAT16 directory fixture with problematic `.`/`..` entries/order/state.
- **Key data:** Dot entries appear after regular files and with inconsistent metadata.
- **Integration/risk/study:** Tests directory structural normalization.

### `sources/base-system/dosfstools/tests/check-dot_entries.xxd`
- **Purpose:** Expected normalized directory layout.
- **Key data:** `.` and `..` restored to canonical leading positions; bad entries replaced/removed (`FSCK...` tombstones).
- **Integration/risk/study:** Validates dot-entry repair semantics.

### `sources/base-system/dosfstools/tests/check-duplicate_names.fsck`
- **Purpose:** FAT16 image containing duplicate 8.3 names in one directory.
- **Key data:** Two `TEST    TXT` entries with different starting clusters.
- **Integration/risk/study:** Exercises duplicate-name conflict handling.

### `sources/base-system/dosfstools/tests/check-duplicate_names.xxd`
- **Purpose:** Expected deduplicated output.
- **Key data:** One duplicate renamed to `FSCK0000000`.
- **Integration/risk/study:** Checks stable auto-rename rule for collisions.

### `sources/base-system/dosfstools/tests/check-encryption_with_duplicate_dirent.fsck`
- **Purpose:** FAT32 encryption-heavy sample containing duplicate directory entries.
- **Key data:** Long-file-name chains, EFS-like artifacts, recycled/system dirs, duplicate dirent patterns.
- **Integration/risk/study:** Stress case for fsck on Windows-produced metadata complexity.

### `sources/base-system/dosfstools/tests/check-encryption_with_duplicate_dirent.xxd`
- **Purpose:** Expected repaired output for duplicate-dirent encryption sample.
- **Key data:** Duplicate/invalid records removed or converted; `FSCK0000000` recovery naming appears.
- **Integration/risk/study:** Ensures fsck survives dense LFN/encryption metadata without cascade corruption.

### `sources/base-system/dosfstools/tests/check-encryption_with_invalid_83.fsck`
- **Purpose:** FAT32 encryption sample with invalid 8.3 short-name records.
- **Key data:** Corrupt short-name bytes present alongside LFN chains.
- **Integration/risk/study:** Validates invalid short-name detection in mixed LFN/SFN trees.

### `sources/base-system/dosfstools/tests/check-encryption_with_invalid_83.xxd`
- **Purpose:** Expected repaired output for invalid-8.3 case.
- **Key data:** Invalid SFN entries removed/replaced; recovery alias (`FSCK...`) inserted.
- **Integration/risk/study:** Confirms fsck avoids breaking remaining LFN chains.

### `sources/base-system/dosfstools/tests/check-fat12_first_cluster.args`
- **Purpose:** Extra test arguments for FAT12 first-cluster scenario.
- **Key data:** `-F 1` (force FAT variant in harness context).
- **Integration/risk/study:** Shared by `test-fsck`; argument semantics are harness-critical.

### `sources/base-system/dosfstools/tests/check-fat12_first_cluster.fsck`
- **Purpose:** FAT12 image with incorrect reserved/first cluster markers.
- **Key data:** Early FAT bytes encode noncanonical values.
- **Integration/risk/study:** Tests boot/FAT header normalization.

### `sources/base-system/dosfstools/tests/check-fat12_first_cluster.xxd`
- **Purpose:** Expected normalized FAT12 reserved entries.
- **Key data:** FAT leading bytes corrected to canonical media/reserved pattern.
- **Integration/risk/study:** Guards against regressions in FAT12 header repair.

### `sources/base-system/dosfstools/tests/check-fat16_dos_cln_shut.fsck`
- **Purpose:** FAT16 dirty/clean shutdown-bit validation fixture.
- **Key data:** FAT reserved entry encodes non-clean state (`...7f` pattern).
- **Integration/risk/study:** Targets DOS clean-shutdown bit logic.

### `sources/base-system/dosfstools/tests/check-fat16_dos_cln_shut.xxd`
- **Purpose:** Expected output after clean-shutdown bit repair.
- **Key data:** Reserved FAT word updated to canonical clean/EOC form.
- **Integration/risk/study:** Confirms status-bit normalization on FAT16.

### `sources/base-system/dosfstools/tests/check-fat16_first_cluster.args`
- **Purpose:** Args for FAT16 first-cluster test.
- **Key data:** `-F 1`.
- **Integration/risk/study:** Keeps image generation/interpretation mode stable.

### `sources/base-system/dosfstools/tests/check-fat16_first_cluster.fsck`
- **Purpose:** FAT16 bad first-cluster/reserved markers fixture.
- **Key data:** FAT start contains invalid zeroed reserved entries.
- **Integration/risk/study:** Exercises FAT16 reserved cluster correction.

### `sources/base-system/dosfstools/tests/check-fat16_first_cluster.xxd`
- **Purpose:** Expected corrected FAT16 reserved entries.
- **Key data:** First FAT entries switched to canonical `f8 ff ff ff...` style.
- **Integration/risk/study:** Byte-level oracle for FAT16 reserved repair.

### `sources/base-system/dosfstools/tests/check-fat32_dos_cln_shut.fsck`
- **Purpose:** FAT32 clean-shutdown status-bit fixture.
- **Key data:** FAT[1] uses noncanonical high bits (`...ff07`).
- **Integration/risk/study:** Tests FAT32 status-bit handling with backup boot/FAT present.

### `sources/base-system/dosfstools/tests/check-fat32_dos_cln_shut.xxd`
- **Purpose:** Expected FAT32 status normalization.
- **Key data:** FAT[1] becomes canonical clean form (`...ff0f`).
- **Integration/risk/study:** Confirms repair consistency across primary/backup FAT areas.

### `sources/base-system/dosfstools/tests/check-fat32_first_cluster.args`
- **Purpose:** Args for FAT32 first-cluster test.
- **Key data:** `-F 1`.
- **Integration/risk/study:** Harness knob for consistent mode.

### `sources/base-system/dosfstools/tests/check-fat32_first_cluster.fsck`
- **Purpose:** FAT32 image with bad cluster-0/cluster-1 reserved values.
- **Key data:** First FAT entry zeroed where media/reserved bits should exist.
- **Integration/risk/study:** Targets reserved entry reconstruction.

### `sources/base-system/dosfstools/tests/check-fat32_first_cluster.xxd`
- **Purpose:** Expected corrected first FAT entries.
- **Key data:** Leading FAT entries restored to canonical `f8ffff0f`/`ffffff0f`.
- **Integration/risk/study:** Regression guard for FAT32 reserved marker logic.

### `sources/base-system/dosfstools/tests/check-huge.fsck`
- **Purpose:** Very large FAT32 corruption fixture (stress/scale case).
- **Key data:** Huge address space (`...0a000021`-scale layout), backup structures present.
- **Integration/risk/study:** Marked `XFAIL` in Makefile; likely flaky/expensive and used to track known limitations.

### `sources/base-system/dosfstools/tests/check-label-different.fsck`
- **Purpose:** FAT32 image where boot-sector volume label and root dir volume-label entry differ.
- **Key data:** Boot label `label1`, root label entry `LABEL2`.
- **Integration/risk/study:** Tests reconciliation policy between boot and root labels.

### `sources/base-system/dosfstools/tests/check-label-different.xxd`
- **Purpose:** Expected reconciled label state.
- **Key data:** Boot label updated to `LABEL2` to match root entry.
- **Integration/risk/study:** Encodes authoritative source precedence rule.

### `sources/base-system/dosfstools/tests/check-label-only-boot.fsck`
- **Purpose:** Label exists only in boot sector; root label entry deleted.
- **Key data:** Boot `label1`, root contains deleted/tombstoned label record.
- **Integration/risk/study:** Tests handling of boot-only labels.

### `sources/base-system/dosfstools/tests/check-label-only-boot.xxd`
- **Purpose:** Expected repair for boot-only label inconsistency.
- **Key data:** Boot label reset to `NO NAME`; root remains deleted.
- **Integration/risk/study:** Shows conservative behavior when root label is absent.

### `sources/base-system/dosfstools/tests/check-label-only-root.fsck`
- **Purpose:** Label exists only in root directory entry.
- **Key data:** Boot `NO NAME`, root volume label `LABEL1`.
- **Integration/risk/study:** Tests root-only label propagation.

### `sources/base-system/dosfstools/tests/check-label-only-root.xxd`
- **Purpose:** Expected reconciled state for root-only label.
- **Key data:** Boot label updated to `LABEL1`; root label preserved.
- **Integration/risk/study:** Confirms root label can backfill boot label.

### `sources/base-system/dosfstools/tests/label-fat32_mkdosfs_label1.label`
- **Purpose:** Expected textual label output for scenario seeded with `mkdosfs` label1.
- **Key data:** Output string `label1`.
- **Integration/risk/study:** Used by `test-label` stdout comparison.

### `sources/base-system/dosfstools/tests/label-fat32_mkdosfs_label1.xxd`
- **Purpose:** FAT image state for baseline `mkdosfs label1`.
- **Key data:** Boot and root volume label entries carry `label1`.
- **Integration/risk/study:** Baseline fixture for label mutation tests.

### `sources/base-system/dosfstools/tests/label-fat32_mkdosfs_label1_dosfslabel_NO_NAME.label`
- **Purpose:** Expected label command output after `dosfslabel` to `NO NAME`.
- **Key data:** Output `NO NAME`.
- **Integration/risk/study:** Captures special sentinel behavior.

### `sources/base-system/dosfstools/tests/label-fat32_mkdosfs_label1_dosfslabel_NO_NAME.xxd`
- **Purpose:** Image after `dosfslabel NO NAME`.
- **Key data:** Boot/root label fields updated to `NO NAME`.
- **Integration/risk/study:** Ensures both storage locations are synchronized.

### `sources/base-system/dosfstools/tests/label-fat32_mkdosfs_label1_dosfslabel_empty.label`
- **Purpose:** Expected stdout for empty-label operation.
- **Key data:** Empty file (no label text).
- **Integration/risk/study:** Distinguishes empty-string label vs named label output.

### `sources/base-system/dosfstools/tests/label-fat32_mkdosfs_label1_dosfslabel_empty.xxd`
- **Purpose:** Image state after clearing label via `dosfslabel`.
- **Key data:** Boot/root label bytes are spaces (blank volume label).
- **Integration/risk/study:** Canonical erased-label representation.

### `sources/base-system/dosfstools/tests/label-fat32_mkdosfs_label1_dosfslabel_label2.label`
- **Purpose:** Expected output after changing label1→label2 with `dosfslabel`.
- **Key data:** `label2`.
- **Integration/risk/study:** Case/content mutation fixture.

### `sources/base-system/dosfstools/tests/label-fat32_mkdosfs_label1_dosfslabel_label2.xxd`
- **Purpose:** Post-change image for previous scenario.
- **Key data:** Boot/root label fields now `label2`.
- **Integration/risk/study:** Validates direct rewrite path.

### `sources/base-system/dosfstools/tests/label-fat32_mkdosfs_label1_mlabel_NO_NAME.label`
- **Purpose:** Expected output for mtools `mlabel` setting `NO NAME`.
- **Key data:** `NO NAME`.
- **Integration/risk/study:** Cross-tool interoperability fixture.

### `sources/base-system/dosfstools/tests/label-fat32_mkdosfs_label1_mlabel_NO_NAME.xxd`
- **Purpose:** Image after `mlabel` writes `NO NAME`.
- **Key data:** Boot/root show `NO NAME`; additional boot copies appear in fixture.
- **Integration/risk/study:** Checks tool-specific write paths still parse correctly.

### `sources/base-system/dosfstools/tests/label-fat32_mkdosfs_label1_mlabel_erase.label`
- **Purpose:** Expected output for `mlabel` erase flow.
- **Key data:** Empty output.
- **Integration/risk/study:** Confirms no label text returned after erase.

### `sources/base-system/dosfstools/tests/label-fat32_mkdosfs_label1_mlabel_erase.xxd`
- **Purpose:** Image after `mlabel` erase operation.
- **Key data:** Root label dirent tombstoned (`e5...`), boot label transitions visible across embedded copies.
- **Integration/risk/study:** Tool-specific erase semantics regression guard.

### `sources/base-system/dosfstools/tests/label-fat32_mkdosfs_label1_xp_erase.label`
- **Purpose:** Expected output for XP-style label erase scenario.
- **Key data:** Empty output.
- **Integration/risk/study:** Captures Windows-compat behavior differences.

### `sources/base-system/dosfstools/tests/label-fat32_mkdosfs_label1_xp_erase.xxd`
- **Purpose:** Image after XP-style erase.
- **Key data:** Root label entry deleted while boot label can remain `label1`.
- **Integration/risk/study:** Important mismatch case (boot/root divergence).

### `sources/base-system/dosfstools/tests/label-fat32_mkdosfs_label1_xp_label2.label`
- **Purpose:** Expected output for XP-style rename to `LABEL2`.
- **Key data:** `LABEL2`.
- **Integration/risk/study:** Tests uppercase/root-oriented label presentation.

### `sources/base-system/dosfstools/tests/label-fat32_mkdosfs_label1_xp_label2.xxd`
- **Purpose:** Image state for XP-style relabel.
- **Key data:** Root label becomes `LABEL2`, boot may retain prior value.
- **Integration/risk/study:** Encodes XP-tool asymmetry.

### `sources/base-system/dosfstools/tests/label-fat32_mkdosfs_none.label`
- **Purpose:** Baseline expected output when mkdosfs creates unlabeled FS.
- **Key data:** Empty output.
- **Integration/risk/study:** Anchor case for “no label” semantics.

### `sources/base-system/dosfstools/tests/label-fat32_mkdosfs_none.xxd`
- **Purpose:** Baseline unlabeled FAT32 image.
- **Key data:** Boot label is blank spaces; no root volume label entry shown.
- **Integration/risk/study:** Starting point for later relabel chains.

### `sources/base-system/dosfstools/tests/label-fat32_mkdosfs_none_dosfslabel_NO_NAME.label`
- **Purpose:** Expected textual output for setting unlabeled FS to `NO NAME` via dosfslabel.
- **Key data:** Empty output in this scenario.
- **Integration/risk/study:** Documents sentinel rendering ambiguity in tool output.

### `sources/base-system/dosfstools/tests/label-fat32_mkdosfs_none_dosfslabel_NO_NAME.xxd`
- **Purpose:** Image after prior scenario.
- **Key data:** Boot label field set to `NO NAME`.
- **Integration/risk/study:** Confirms on-disk write despite empty textual output.

### `sources/base-system/dosfstools/tests/label-fat32_mkdosfs_none_dosfslabel_label1.label`
- **Purpose:** Expected output fixture for dosfslabel on initially unlabeled image.
- **Key data:** Empty file.
- **Integration/risk/study:** Output semantics are command-sequence dependent; keep as exact oracle.

### `sources/base-system/dosfstools/tests/label-fat32_mkdosfs_none_dosfslabel_label1.xxd`
- **Purpose:** Resulting image for previous case.
- **Key data:** Boot label field contains `label1`.
- **Integration/risk/study:** Shows label may exist on disk even when fixture output is empty.

### `sources/base-system/dosfstools/tests/label-fat32_mkdosfs_none_dosfslabel_label1_xp_label2.label`
- **Purpose:** Expected output in mixed dosfslabel→XP relabel chain.
- **Key data:** `LABEL2`.
- **Integration/risk/study:** Cross-tool precedence test.

### `sources/base-system/dosfstools/tests/label-fat32_mkdosfs_none_dosfslabel_label1_xp_label2.xxd`
- **Purpose:** On-disk result for mixed relabel chain.
- **Key data:** Root label `LABEL2`; boot label may still reflect earlier value.
- **Integration/risk/study:** Encodes mismatch tolerated by toolchain.

### `sources/base-system/dosfstools/tests/label-fat32_mkdosfs_none_xp_label1.label`
- **Purpose:** Expected output when XP-style tool sets label on unlabeled FS.
- **Key data:** `LABEL1`.
- **Integration/risk/study:** Windows-style path coverage.

### `sources/base-system/dosfstools/tests/label-fat32_mkdosfs_none_xp_label1.xxd`
- **Purpose:** Resulting image from prior XP-label scenario.
- **Key data:** Root label entry `LABEL1`; boot label remains blank.
- **Integration/risk/study:** Tests root-only labeling behavior.

### `sources/base-system/dosfstools/tests/label-fat32_mkdosfs_none_xp_label1_dosfslabel_label2.label`
- **Purpose:** Expected output for XP label then dosfslabel relabel chain.
- **Key data:** `label2`.
- **Integration/risk/study:** Cross-tool normalization and case behavior.

### `sources/base-system/dosfstools/tests/label-fat32_mkdosfs_none_xp_label1_dosfslabel_label2.xxd`
- **Purpose:** On-disk image for previous chain.
- **Key data:** Boot/root both converge to `label2`.
- **Integration/risk/study:** Demonstrates dosfslabel syncs both locations after XP root-only write.

### `sources/base-system/dosfstools/tests/label-fat32_xp_label1.label`
- **Purpose:** Expected label output for XP-origin image with label set.
- **Key data:** `LABEL1`.
- **Integration/risk/study:** Compatibility fixture for non-mkdosfs boot code.

### `sources/base-system/dosfstools/tests/label-fat32_xp_label1.xxd`
- **Purpose:** XP-style FAT32 image containing root label `LABEL1`.
- **Key data:** Boot sector still `NO NAME`; root has `LABEL1`; includes XP boot code blocks.
- **Integration/risk/study:** Ensures parser handles richer OEM/boot layouts.

### `sources/base-system/dosfstools/tests/label-fat32_xp_none.label`
- **Purpose:** Expected output for unlabeled XP-style image.
- **Key data:** Empty output.
- **Integration/risk/study:** Baseline XP “no label” behavior.

### `sources/base-system/dosfstools/tests/label-fat32_xp_none.xxd`
- **Purpose:** XP-style unlabeled on-disk fixture.
- **Key data:** Boot `NO NAME`, no active root volume-label entry.
- **Integration/risk/study:** Starting point for XP relabel scenarios.

### `sources/base-system/dosfstools/tests/label-fat32_xp_none_dosfslabel_label1.label`
- **Purpose:** Expected textual output fixture for applying `dosfslabel` to unlabeled XP image.
- **Key data:** Empty file in this work item.
- **Integration/risk/study:** The paired `.xxd` is not present in the provided chunk, so final on-disk delta cannot be confirmed here.

