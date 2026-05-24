# Research: sources/base-system/util-linux/tests/ts/blkid/images-fs/fat32_mkdosfs_none_xp_label1_dosfslabel_label2.img.xz

Source group: `group-009396-f44df50b42e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/util-linux/tests/ts/blkid/images-fs/adaptec-raid.img.xz`
- **Purpose:** RAID-signature fixture for Adaptec metadata detection.
- **Important symbols/config:** Basename `adaptec-raid` becomes low-probe subtest name; compressed XZ image.
- **Dependencies:** `xz -dc`, `blkid --probe --output udev`, libblkid RAID probes.
- **Integration role:** Validates RAID usage classification/signature matching in `tests/ts/blkid/low-probe`.
- **Risks/study notes:** Small synthetic images can overfit signature offsets; compare with DDF/ISW/NVIDIA fixtures for collision checks.

### FILE: `sources/base-system/util-linux/tests/ts/blkid/images-fs/apfs.img.xz`
- **Purpose:** APFS filesystem signature fixture.
- **Important symbols/config:** Subtest key `apfs`; single-image probe path.
- **Dependencies:** XZ decompression + APFS superblock recognizer in libblkid.
- **Integration role:** Ensures APFS is recognized and emits expected udev-style keys.
- **Risks/study notes:** Likely minimal image, so feature-completeness is not tested, only identification.

### FILE: `sources/base-system/util-linux/tests/ts/blkid/images-fs/bcache-B.img.xz`
- **Purpose:** bcache metadata variant “B”.
- **Important symbols/config:** Subtest `bcache-B`.
- **Dependencies:** bcache probe logic in libblkid.
- **Integration role:** Confirms variant-specific bcache signature handling.
- **Risks/study notes:** Tiny fixture suggests signature-only path; cross-check against `bcache-C` and journal fixture.

### FILE: `sources/base-system/util-linux/tests/ts/blkid/images-fs/bcache-C.img.xz`
- **Purpose:** bcache metadata variant “C”.
- **Important symbols/config:** Subtest `bcache-C`; notably larger than `-B`.
- **Dependencies:** bcache probe + XZ decompression.
- **Integration role:** Covers a second on-disk bcache layout/version path.
- **Risks/study notes:** Version drift in bcache on-disk format can silently reduce coverage.

### FILE: `sources/base-system/util-linux/tests/ts/blkid/images-fs/bcache-journal.img.xz`
- **Purpose:** bcache journal-focused signature fixture.
- **Important symbols/config:** Subtest `bcache-journal`.
- **Dependencies:** bcache/journal recognizers in blkid.
- **Integration role:** Tests that journal-bearing images are still typed correctly.
- **Risks/study notes:** Journal content may mask primary signatures in edge cases; useful for regression triage.

### FILE: `sources/base-system/util-linux/tests/ts/blkid/images-fs/bcachefs-2.img.xz`
- **Purpose:** bcachefs format variant 2 fixture.
- **Important symbols/config:** Subtest `bcachefs-2`.
- **Dependencies:** bcachefs probe support in libblkid.
- **Integration role:** Versioned bcachefs detection coverage.
- **Risks/study notes:** Keep paired with `bcachefs`, `bcachefs-3` to catch version-regression gaps.

### FILE: `sources/base-system/util-linux/tests/ts/blkid/images-fs/bcachefs-3.img.xz`
- **Purpose:** bcachefs format variant 3 fixture.
- **Important symbols/config:** Subtest `bcachefs-3`; larger sample.
- **Dependencies:** bcachefs probe path.
- **Integration role:** Extends version matrix for bcachefs signature matching.
- **Risks/study notes:** Larger image may exercise additional offsets, but still mostly identity testing.

### FILE: `sources/base-system/util-linux/tests/ts/blkid/images-fs/bcachefs.img.xz`
- **Purpose:** baseline bcachefs fixture.
- **Important symbols/config:** Subtest `bcachefs`.
- **Dependencies:** libblkid filesystem probes.
- **Integration role:** Core bcachefs detection reference in low-probe run.
- **Risks/study notes:** Baseline plus versioned variants should be updated together.

### FILE: `sources/base-system/util-linux/tests/ts/blkid/images-fs/befs.img.xz`
- **Purpose:** BeFS identification fixture.
- **Important symbols/config:** Subtest `befs`; relatively large.
- **Dependencies:** BeFS signature parser.
- **Integration role:** Keeps less-common FS detector from regressing.
- **Risks/study notes:** Rare FS probes are prone to accidental breakage due to low real-world validation.

### FILE: `sources/base-system/util-linux/tests/ts/blkid/images-fs/bfs.img.xz`
- **Purpose:** BFS filesystem signature fixture.
- **Important symbols/config:** Subtest `bfs`.
- **Dependencies:** BFS recognition in libblkid.
- **Integration role:** Legacy FS coverage.
- **Risks/study notes:** Name ambiguity (“bfs”) can create confusion in docs/log parsing; keep explicit path references.

### FILE: `sources/base-system/util-linux/tests/ts/blkid/images-fs/bitlocker-win7.img.xz`
- **Purpose:** BitLocker (Windows 7 style) encrypted volume signature.
- **Important symbols/config:** Subtest `bitlocker-win7`.
- **Dependencies:** Crypto/container probe logic.
- **Integration role:** Ensures encrypted-volume usage/signature detection accuracy.
- **Risks/study notes:** Windows-version-specific metadata differences merit separate fixtures (good pattern here).

### FILE: `sources/base-system/util-linux/tests/ts/blkid/images-fs/bluestore.img.xz`
- **Purpose:** Ceph BlueStore signature fixture.
- **Important symbols/config:** Subtest `bluestore`.
- **Dependencies:** BlueStore superblock recognizer.
- **Integration role:** Non-POSIX filesystem/container detection coverage.
- **Risks/study notes:** Small fixture likely does not validate internal object-store consistency, only probe ID.

### FILE: `sources/base-system/util-linux/tests/ts/blkid/images-fs/btrfs.img.xz`
- **Purpose:** Btrfs detection fixture.
- **Important symbols/config:** Subtest `btrfs`; larger sample.
- **Dependencies:** btrfs superblock parsing path in libblkid.
- **Integration role:** Core mainstream filesystem detection check.
- **Risks/study notes:** Btrfs has multiple superblock mirrors; synthetic fixture may not cover all mirror positions.

### FILE: `sources/base-system/util-linux/tests/ts/blkid/images-fs/cramfs-big.img.xz`
- **Purpose:** Larger cramfs fixture variant.
- **Important symbols/config:** Subtest `cramfs-big`.
- **Dependencies:** cramfs probe path.
- **Integration role:** Complements tiny `cramfs.img.xz` with larger/possibly different layout.
- **Risks/study notes:** Good for catching size/offset assumptions in parsers.

### FILE: `sources/base-system/util-linux/tests/ts/blkid/images-fs/cramfs.img.xz`
- **Purpose:** Minimal cramfs signature fixture.
- **Important symbols/config:** Subtest `cramfs`.
- **Dependencies:** cramfs magic/superblock recognizer.
- **Integration role:** Fast baseline cramfs ID test.
- **Risks/study notes:** Very small image likely validates only magic-path logic.

### FILE: `sources/base-system/util-linux/tests/ts/blkid/images-fs/cs_fvault2.img.xz`
- **Purpose:** CoreStorage/FileVault2 encrypted metadata fixture.
- **Important symbols/config:** Subtest `cs_fvault2`.
- **Dependencies:** crypto/container probe set.
- **Integration role:** Apple encrypted-volume identification regression guard.
- **Risks/study notes:** Encrypted container probes are sensitive to false positives; keep alongside APFS/HFS-family fixtures.

### FILE: `sources/base-system/util-linux/tests/ts/blkid/images-fs/ddf-raid.img.xz`
- **Purpose:** DDF RAID metadata fixture.
- **Important symbols/config:** Subtest `ddf-raid`.
- **Dependencies:** RAID metadata parsers in libblkid.
- **Integration role:** Standardized DDF RAID detection coverage.
- **Risks/study notes:** RAID signatures at device tails can conflict with stale metadata scenarios not represented here.

### FILE: `sources/base-system/util-linux/tests/ts/blkid/images-fs/drbd-v08.img.xz`
- **Purpose:** DRBD v08 metadata detection.
- **Important symbols/config:** Subtest `drbd-v08`.
- **Dependencies:** DRBD probe logic.
- **Integration role:** Versioned DRBD regression check.
- **Risks/study notes:** Must be retained with v09 fixture to preserve version-disambiguation behavior.

### FILE: `sources/base-system/util-linux/tests/ts/blkid/images-fs/drbd-v09.img.xz`
- **Purpose:** DRBD v09 metadata detection.
- **Important symbols/config:** Subtest `drbd-v09`.
- **Dependencies:** DRBD probe path.
- **Integration role:** Confirms newer DRBD signature branch.
- **Risks/study notes:** Similar binary shape to v08 can expose off-by-offset bugs.

### FILE: `sources/base-system/util-linux/tests/ts/blkid/images-fs/drbdmanage-control-volume.img.xz`
- **Purpose:** DRBDmanage control-volume fixture.
- **Important symbols/config:** Subtest `drbdmanage-control-volume`.
- **Dependencies:** DRBD-related recognizers.
- **Integration role:** Adds management/control-plane metadata case beyond raw DRBD volume.
- **Risks/study notes:** Name implies specialized metadata; avoid treating as generic DRBD in downstream tooling.

### FILE: `sources/base-system/util-linux/tests/ts/blkid/images-fs/erofs.img.xz`
- **Purpose:** EROFS signature fixture.
- **Important symbols/config:** Subtest `erofs`.
- **Dependencies:** EROFS probe in libblkid.
- **Integration role:** Ensures read-only modern FS detection remains intact.
- **Risks/study notes:** Tiny fixture likely does not cover optional feature bits.

### FILE: `sources/base-system/util-linux/tests/ts/blkid/images-fs/exfat.img.xz`
- **Purpose:** exFAT filesystem detection fixture.
- **Important symbols/config:** Subtest `exfat`.
- **Dependencies:** exFAT parser + encoding handling in probe output.
- **Integration role:** Main exFAT ID regression case.
- **Risks/study notes:** exFAT label/charset edge cases may need additional fixtures beyond this baseline.

### FILE: `sources/base-system/util-linux/tests/ts/blkid/images-fs/ext2.img.xz`
- **Purpose:** ext2 signature fixture.
- **Important symbols/config:** Subtest `ext2`.
- **Dependencies:** ext superblock probe logic.
- **Integration role:** Baseline ext-family version disambiguation.
- **Risks/study notes:** ext2/ext3/ext4 overlap makes negative/priority logic critical.

### FILE: `sources/base-system/util-linux/tests/ts/blkid/images-fs/ext3.img.xz`
- **Purpose:** ext3 signature fixture.
- **Important symbols/config:** Subtest `ext3`; includes journal-era metadata.
- **Dependencies:** ext probe/journal feature-bit logic.
- **Integration role:** Distinguishes ext3 from ext2/ext4.
- **Risks/study notes:** Feature-bit handling regressions commonly collapse ext3->ext2/ext4.

### FILE: `sources/base-system/util-linux/tests/ts/blkid/images-fs/ext4.img.xz`
- **Purpose:** ext4 signature fixture.
- **Important symbols/config:** Subtest `ext4`; also used by `usages` test via decompression.
- **Dependencies:** ext4 probe, `xz`, `blkid --probe`.
- **Integration role:** Core filesystem detection and usage-classification coverage.
- **Risks/study notes:** Because ext4 is reused in multiple tests, corruption here affects broad test surface.

### FILE: `sources/base-system/util-linux/tests/ts/blkid/images-fs/f2fs.img.xz`
- **Purpose:** F2FS signature fixture.
- **Important symbols/config:** Subtest `f2fs`.
- **Dependencies:** F2FS recognizer in libblkid.
- **Integration role:** Flash-optimized FS detection regression check.
- **Risks/study notes:** Large-ish fixture suggests broader metadata presence; still not a full functional FS test.

### FILE: `sources/base-system/util-linux/tests/ts/blkid/images-fs/fat.img.xz`
- **Purpose:** generic FAT fixture.
- **Important symbols/config:** Subtest `fat`.
- **Dependencies:** FAT probe stack.
- **Integration role:** Base FAT identification sanity check.
- **Risks/study notes:** FAT family ambiguity requires matrix fixtures (provided below).

### FILE: `sources/base-system/util-linux/tests/ts/blkid/images-fs/fat16_noheads.img.xz`
- **Purpose:** FAT16 fixture with atypical/absent geometry heads info.
- **Important symbols/config:** Subtest `fat16_noheads`.
- **Dependencies:** FAT BPB parsing tolerant to missing CHS-like fields.
- **Integration role:** Regression guard for non-standard FAT16 boot sector geometry.
- **Risks/study notes:** Important for robust probing of old/embedded media images.

### FILE: `sources/base-system/util-linux/tests/ts/blkid/images-fs/fat32_cp850_O_tilde.img.xz`
- **Purpose:** FAT32 label/codepage edge case (`cp850`, `O~` style character mapping).
- **Important symbols/config:** Subtest `fat32_cp850_O_tilde`.
- **Dependencies:** FAT label charset conversion path.
- **Integration role:** Validates label decoding behavior in udev/export outputs.
- **Risks/study notes:** Locale/charset regressions are subtle and often platform-dependent.

### FILE: `sources/base-system/util-linux/tests/ts/blkid/images-fs/fat32_label_64MB.img.xz`
- **Purpose:** FAT32 label handling on specific size profile (64MB image).
- **Important symbols/config:** Subtest `fat32_label_64MB`.
- **Dependencies:** FAT32 BPB + label extraction.
- **Integration role:** Checks that label parsing is stable across sizing/cluster layout.
- **Risks/study notes:** FAT32 minimum/threshold sizing historically causes edge behavior.

### FILE: `sources/base-system/util-linux/tests/ts/blkid/images-fs/fat32_mkdosfs_label1.img.xz`
- **Purpose:** Baseline FAT32 created by `mkdosfs` with initial label (`label1`).
- **Important symbols/config:** Subtest key encodes provenance (`mkdosfs`) and label state.
- **Dependencies:** FAT label parser.
- **Integration role:** Anchor case for label-mutation matrix.
- **Risks/study notes:** Treat as reference for comparing downstream label tools.

### FILE: `sources/base-system/util-linux/tests/ts/blkid/images-fs/fat32_mkdosfs_label1_dosfslabel_NO_NAME.img.xz`
- **Purpose:** FAT32 label transitioned to `NO NAME` via `dosfslabel`.
- **Important symbols/config:** Encodes tool (`dosfslabel`) + expected label state.
- **Dependencies:** FAT label and “empty/default label” interpretation logic.
- **Integration role:** Detects semantics differences between explicit default label and true empty label.
- **Risks/study notes:** Easy source of regressions in normalization/output formatting.

### FILE: `sources/base-system/util-linux/tests/ts/blkid/images-fs/fat32_mkdosfs_label1_dosfslabel_empty.img.xz`
- **Purpose:** FAT32 label erased to empty via `dosfslabel`.
- **Important symbols/config:** Subtest captures “empty” state distinct from `NO NAME`.
- **Dependencies:** FAT volume label extraction and null handling.
- **Integration role:** Verifies blank-label representation path.
- **Risks/study notes:** Output can vary by frontend format (`udev`, `value`, `json`).

### FILE: `sources/base-system/util-linux/tests/ts/blkid/images-fs/fat32_mkdosfs_label1_dosfslabel_label2.img.xz`
- **Purpose:** FAT32 relabeled from `label1` to `label2` via `dosfslabel`.
- **Important symbols/config:** Tool-transition encoded in filename.
- **Dependencies:** FAT label mutation recognition.
- **Integration role:** Positive relabel case for dosfslabel path.
- **Risks/study notes:** Should be compared with `mlabel` and XP variants for consistency.

### FILE: `sources/base-system/util-linux/tests/ts/blkid/images-fs/fat32_mkdosfs_label1_mlabel_NO_NAME.img.xz`
- **Purpose:** Same baseline, relabeled via `mlabel` to `NO NAME`.
- **Important symbols/config:** Distinguishes `mlabel` semantics from `dosfslabel`.
- **Dependencies:** FAT label parser (tool-agnostic output).
- **Integration role:** Cross-tool compatibility test.
- **Risks/study notes:** Different tools may write different directory-entry/BPB fields.

### FILE: `sources/base-system/util-linux/tests/ts/blkid/images-fs/fat32_mkdosfs_label1_mlabel_erase.img.xz`
- **Purpose:** Baseline label erased using `mlabel`.
- **Important symbols/config:** `mlabel_erase` encoded state.
- **Dependencies:** FAT empty-label interpretation.
- **Integration role:** Another branch in label-state matrix.
- **Risks/study notes:** Helps isolate whether parser relies on a single metadata location.

### FILE: `sources/base-system/util-linux/tests/ts/blkid/images-fs/fat32_mkdosfs_label1_xp_erase.img.xz`
- **Purpose:** XP-style erase behavior after mkdosfs baseline.
- **Important symbols/config:** `xp_erase` indicates Windows XP write semantics.
- **Dependencies:** FAT parser tolerance for XP-specific field updates.
- **Integration role:** Cross-OS label-handling compatibility regression test.
- **Risks/study notes:** XP can leave different residual metadata than Linux tools.

### FILE: `sources/base-system/util-linux/tests/ts/blkid/images-fs/fat32_mkdosfs_label1_xp_label2.img.xz`
- **Purpose:** XP-style relabel to `label2` after mkdosfs baseline.
- **Important symbols/config:** Encodes Windows mutation path.
- **Dependencies:** FAT label decode/output.
- **Integration role:** Validates equivalent final label despite different writer implementation.
- **Risks/study notes:** Good oracle for parser robustness against mixed tooling history.

### FILE: `sources/base-system/util-linux/tests/ts/blkid/images-fs/fat32_mkdosfs_none.img.xz`
- **Purpose:** FAT32 from mkdosfs with no initial label.
- **Important symbols/config:** `none` baseline for unlabeled state.
- **Dependencies:** FAT default/empty label handling.
- **Integration role:** Base case for “add label later” scenarios.
- **Risks/study notes:** Distinguish genuine no-label from implicit `NO NAME` in outputs.

### FILE: `sources/base-system/util-linux/tests/ts/blkid/images-fs/fat32_mkdosfs_none_dosfslabel_NO_NAME.img.xz`
- **Purpose:** Unlabeled mkdosfs image set to `NO NAME` via dosfslabel.
- **Important symbols/config:** Explicit default label path.
- **Dependencies:** FAT label normalizer.
- **Integration role:** Verifies transition from none→default string.
- **Risks/study notes:** Useful for UI/CLI parity where defaults may be suppressed.

### FILE: `sources/base-system/util-linux/tests/ts/blkid/images-fs/fat32_mkdosfs_none_dosfslabel_label1.img.xz`
- **Purpose:** Unlabeled mkdosfs image labeled `label1` using dosfslabel.
- **Important symbols/config:** none→label1 transition.
- **Dependencies:** FAT label parser.
- **Integration role:** Positive set-label path from blank baseline.
- **Risks/study notes:** Compare with XP-label and mlabel equivalents for field precedence bugs.

### FILE: `sources/base-system/util-linux/tests/ts/blkid/images-fs/fat32_mkdosfs_none_dosfslabel_label1_xp_label2.img.xz`
- **Purpose:** Multi-step history: dosfslabel then XP relabel.
- **Important symbols/config:** Chain encoded in filename.
- **Dependencies:** FAT parser resilient to mixed metadata histories.
- **Integration role:** Stress case for “last writer wins” semantics.
- **Risks/study notes:** High-value fixture for precedence conflicts between BPB and root dir labels.

### FILE: `sources/base-system/util-linux/tests/ts/blkid/images-fs/fat32_mkdosfs_none_xp_label1.img.xz`
- **Purpose:** Unlabeled mkdosfs image labeled via XP.
- **Important symbols/config:** none→xp_label1.
- **Dependencies:** FAT parser + XP-written metadata compatibility.
- **Integration role:** Cross-platform label set case.
- **Risks/study notes:** Prevents Linux-only assumptions in label extraction.

### FILE: `sources/base-system/util-linux/tests/ts/blkid/images-fs/fat32_mkdosfs_none_xp_label1_dosfslabel_label2.img.xz`
- **Purpose:** XP label then dosfslabel relabel chain.
- **Important symbols/config:** Mixed tool sequence.
- **Dependencies:** FAT parser conflict-resolution logic.
- **Integration role:** Ensures stable final label under mixed mutations.
- **Risks/study notes:** Valuable for real-world removable media edited across OSes.

### FILE: `sources/base-system/util-linux/tests/ts/blkid/images-fs/fat32_xp_label1.img.xz`
- **Purpose:** FAT32 baseline created/labeled in XP style with label1.
- **Important symbols/config:** `xp_label1`.
- **Dependencies:** FAT parser, DOS/Windows metadata handling.
- **Integration role:** XP-origin baseline for comparison set.
- **Risks/study notes:** Keep separate from mkdosfs baselines due to structural differences.

### FILE: `sources/base-system/util-linux/tests/ts/blkid/images-fs/fat32_xp_none.img.xz`
- **Purpose:** XP-style FAT32 with no label.
- **Important symbols/config:** `xp_none`.
- **Dependencies:** FAT unlabeled-state handling.
- **Integration role:** XP-origin no-label baseline.
- **Risks/study notes:** Needed to avoid assuming mkdosfs-style empty state encoding.

### FILE: `sources/base-system/util-linux/tests/ts/blkid/images-fs/fat32_xp_none_dosfslabel_label1.img.xz`
- **Purpose:** XP none baseline relabeled by dosfslabel to label1.
- **Important symbols/config:** Cross-tool transition encoded.
- **Dependencies:** FAT parser with mixed-writer media.
- **Integration role:** Tests interoperability mutation path.
- **Risks/study notes:** Good at exposing tool-specific residual artifacts.

### FILE: `sources/base-system/util-linux/tests/ts/blkid/images-fs/fat32_xp_none_mlabel_label1.img.xz`
- **Purpose:** XP none baseline relabeled by mlabel.
- **Important symbols/config:** XP + mtools combination.
- **Dependencies:** FAT label extraction from mixed metadata updates.
- **Integration role:** Third tool-path in XP-origin matrix.
- **Risks/study notes:** Together with dosfslabel variant, helps isolate writer-specific effects.

### FILE: `sources/base-system/util-linux/tests/ts/blkid/images-fs/gfs2.img.xz`
- **Purpose:** GFS2 filesystem signature fixture.
- **Important symbols/config:** Subtest `gfs2`.
- **Dependencies:** GFS2 superblock recognizer in libblkid.
- **Integration role:** Cluster filesystem identification coverage.
- **Risks/study notes:** Cluster FS metadata can resemble others at coarse level; fixture guards against misclassification.

---

**Cross-cutting study notes for this group**
- All files are consumed by `tests/ts/blkid/low-probe`, where `basename(.img.xz)` is the subtest ID and probing is `blkid --probe --output udev`.
- Coverage is primarily **identification**, not mount/runtime correctness.
- The FAT32 matrix is intentionally a **label-state transition corpus** across `mkdosfs`, `dosfslabel`, `mlabel`, and XP writers; it is the highest regression-sensitivity area in this batch.

