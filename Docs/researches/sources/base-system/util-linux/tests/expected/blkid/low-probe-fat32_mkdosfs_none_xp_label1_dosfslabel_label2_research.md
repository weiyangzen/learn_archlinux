# Research: sources/base-system/util-linux/tests/expected/blkid/low-probe-fat32_mkdosfs_none_xp_label1_dosfslabel_label2

Source group: `group-009302-2b9d0a9825db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/tests/expected/blkid/cache`
Purpose: verifies cached blkid output in both key/value and XML-like cache-entry form.  
Key symbols/config: `UUID`, `TYPE=swap`, `<device DEVNO TIME ...>`.  
Deps/integration/risk/study: depends on cache writer/reader formatting; fragile to cache schema or attribute-order changes.

### `sources/base-system/util-linux/tests/expected/blkid/dm-err`
Purpose: asserts device-mapper probe error path behavior.  
Key symbols/config: lifecycle lines plus `Return code: 2`.  
Deps/integration/risk/study: tied to probe init/deinit flow; risk is error-code semantic drift.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-adaptec-raid`
Purpose: validates low-level signature detection for Adaptec RAID member.  
Key symbols/config: `ID_FS_TYPE=adaptec_raid_member`, `ID_FS_USAGE=raid`, `ID_FS_VERSION=8`.  
Deps/integration/risk/study: depends on RAID superblock parser; version parsing regressions are key risk.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-apfs`
Purpose: verifies APFS identification and core geometry fields.  
Key symbols/config: `ID_FS_TYPE=apfs`, block sizes, UUID tags.  
Deps/integration/risk/study: depends on APFS magic/offset decoder; UUID normalization and escaped output are risk points.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-bcache-B`
Purpose: validates bcache member detection (format variant B).  
Key symbols/config: `TYPE=bcache`, `USAGE=other`, `VERSION=1`, UUID.  
Deps/integration/risk/study: parser version handling is critical; usage classification changes can break consumers.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-bcache-C`
Purpose: validates bcache member detection (variant C).  
Key symbols/config: `TYPE=bcache`, `VERSION=0`, UUID.  
Deps/integration/risk/study: same detector as other bcache tests; ensures backward signature support.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-bcache-journal`
Purpose: checks bcache journal-labeled member metadata extraction.  
Key symbols/config: label + UUID + `VERSION=3`.  
Deps/integration/risk/study: label encoding path (`_ENC`) and journal-specific metadata are regression hotspots.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-bcachefs`
Purpose: validates bcachefs probing for early on-disk version.  
Key symbols/config: `TYPE=bcachefs`, fs/sub UUID, label, `VERSION=0.13`.  
Deps/integration/risk/study: depends on bcachefs superblock evolution; version-gated field decoding is risk.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-bcachefs-2`
Purpose: bcachefs variant with per-device sub-label and different block size.  
Key symbols/config: `BLOCK_SIZE=512`, `LABEL_SUB`, fs/sub UUIDs, `VERSION=0.24`.  
Deps/integration/risk/study: validates multi-device metadata mapping and escaping (`Device\x20Label`).

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-bcachefs-3`
Purpose: bcachefs newer-format probe expectation.  
Key symbols/config: `LABEL=FS_Label`, `LABEL_SUB=dev.1`, `VERSION=1.33`.  
Deps/integration/risk/study: confirms compatibility across format generations; risk from parser strictness changes.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-befs`
Purpose: tests BeFS little-endian filesystem detection.  
Key symbols/config: `TYPE=befs`, `ENDIANNESS=LITTLE`, UUID/version fields.  
Deps/integration/risk/study: endian interpretation must remain stable.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-bfs`
Purpose: minimal BFS filesystem signature test.  
Key symbols/config: only `TYPE=bfs`, `USAGE=filesystem`.  
Deps/integration/risk/study: smoke test for sparse tag output; risk is over/under-reporting extra fields.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-bitlocker-win7`
Purpose: validates BitLocker volume recognition and metadata.  
Key symbols/config: `TYPE=BitLocker`, `USAGE=crypto`, long label, UUID, `VERSION=2`.  
Deps/integration/risk/study: crypto detector and label escaping are key integration points.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-bluestore`
Purpose: checks Ceph BlueStore signature detection.  
Key symbols/config: `TYPE=ceph_bluestore`, `USAGE=other`.  
Deps/integration/risk/study: classification-only test; risk is misclassification as generic data.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-btrfs`
Purpose: validates Btrfs probe including fs/subvolume UUID fields and geometry.  
Key symbols/config: `TYPE=btrfs`, `FSLASTBLOCK`, `FSSIZE`, `UUID`, `UUID_SUB`.  
Deps/integration/risk/study: superblock layout decode and sub-UUID extraction are sensitive.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-cramfs`
Purpose: tests cramfs little-endian metadata extraction.  
Key symbols/config: `TYPE=cramfs`, label, `VERSION=2`, `ENDIANNESS=LITTLE`.  
Deps/integration/risk/study: used by many output-format tests; endian and label bytes must stay consistent.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-cramfs-big`
Purpose: big-endian cramfs variant validation.  
Key symbols/config: `ENDIANNESS=BIG`, label `Compressed`.  
Deps/integration/risk/study: guards dual-endian parser behavior.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-cs_fvault2`
Purpose: validates CoreStorage/FileVault2 crypto container detection.  
Key symbols/config: `TYPE=cs_fvault2`, `USAGE=crypto`, UUID, `VERSION=1`.  
Deps/integration/risk/study: crypto stack integration; incorrect usage tag would impact filtering.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-ddf-raid`
Purpose: tests DDF RAID member probe, including non-ASCII UUID encoding path.  
Key symbols/config: `TYPE=ddf_raid_member`, `UUID`, `UUID_ENC`, `VERSION=01.02.00`.  
Deps/integration/risk/study: text encoding/escaping robustness is central.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-drbd-v08`
Purpose: DRBD v08 metadata recognition.  
Key symbols/config: `TYPE=drbd`, `USAGE=raid`, fixed UUID, `VERSION=v08`.  
Deps/integration/risk/study: version discriminator correctness is key.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-drbd-v09`
Purpose: DRBD v09 metadata recognition.  
Key symbols/config: same core tags with `VERSION=v09`.  
Deps/integration/risk/study: ensures parser can distinguish adjacent DRBD generations.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-drbdmanage-control-volume`
Purpose: identifies drbdmanage control volume signature.  
Key symbols/config: `TYPE=drbdmanage_control_volume`, UUID, `VERSION=1`.  
Deps/integration/risk/study: niche detector; risk is accidental fallback to generic type.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-erofs`
Purpose: validates EROFS filesystem probe.  
Key symbols/config: `TYPE=erofs`, block size, fs size, UUID.  
Deps/integration/risk/study: depends on EROFS superblock parsing.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-exfat`
Purpose: tests exFAT detection with Unicode label handling.  
Key symbols/config: `TYPE=exfat`, Cyrillic label + `_ENC`, UUID/version.  
Deps/integration/risk/study: Unicode normalization and escaping are key risk areas.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-ext2`
Purpose: ext2 full metadata probe baseline.  
Key symbols/config: block/fs sizes, label, UUID, `VERSION=1.0`.  
Deps/integration/risk/study: shared ext parser path; size math regressions likely to surface here.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-ext3`
Purpose: ext3 probe with secondary type reporting.  
Key symbols/config: `TYPE=ext3`, `SEC_TYPE=ext2`, standard ext fields.  
Deps/integration/risk/study: journaling feature detection and sec-type reporting must remain stable.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-ext4`
Purpose: ext4 metadata probe baseline.  
Key symbols/config: ext sizes, label, UUID, `TYPE=ext4`.  
Deps/integration/risk/study: anchors many filesystem-usage expectations.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-f2fs`
Purpose: validates F2FS detection and version extraction.  
Key symbols/config: `TYPE=f2fs`, label, UUID, `VERSION=1.15`.  
Deps/integration/risk/study: parser must track on-disk minor revisions.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-fat`
Purpose: FAT12/vfat probe with both volume label sources.  
Key symbols/config: `TYPE=vfat`, `SEC_TYPE=msdos`, `LABEL` + `LABEL_FATBOOT`, `VERSION=FAT12`.  
Deps/integration/risk/study: FAT label precedence rules are critical.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-fat16_noheads`
Purpose: FAT16 edge case without CHS heads-style assumptions.  
Key symbols/config: `VERSION=FAT16`, `FSBLOCKSIZE=4096`, label escaping.  
Deps/integration/risk/study: geometry inference differences can alter computed sizes.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-fat32_cp850_O_tilde`
Purpose: FAT32 codepage/byte-label handling test.  
Key symbols/config: encoded label bytes `\xe5...`, `TYPE=vfat`, `VERSION=FAT32`.  
Deps/integration/risk/study: locale/codepage behavior and escape fidelity are risks.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-fat32_label_64MB`
Purpose: FAT32 normal label case on larger image.  
Key symbols/config: label `BINGO`, UUID, `VERSION=FAT32`.  
Deps/integration/risk/study: baseline for FAT32 label read path.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-fat32_mkdosfs_label1`
Purpose: validates mkdosfs-labeled FAT32 metadata.  
Key symbols/config: label appears in both `LABEL` and `LABEL_FATBOOT`.  
Deps/integration/risk/study: label-source consistency check.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-fat32_mkdosfs_label1_dosfslabel_NO_NAME`
Purpose: tests `dosfslabel` overwrite to `NO_NAME`.  
Key symbols/config: `LABEL=NO_NAME` only, no `LABEL_FATBOOT`.  
Deps/integration/risk/study: precedence and overwrite semantics under post-format relabel.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-fat32_mkdosfs_label1_dosfslabel_empty`
Purpose: tests empty FAT32 label after relabel operation.  
Key symbols/config: no label fields, retains UUID/type/version.  
Deps/integration/risk/study: absence-of-tag behavior is explicitly validated.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-fat32_mkdosfs_label1_dosfslabel_label2`
Purpose: tests relabel from `label1` to `label2` in both label stores.  
Key symbols/config: `LABEL` and `LABEL_FATBOOT` both `label2`.  
Deps/integration/risk/study: dual-store synchronization expectations.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-fat32_mkdosfs_label1_mlabel_NO_NAME`
Purpose: mtools `mlabel` path to `NO_NAME`.  
Key symbols/config: `LABEL=NO_NAME`, FAT32 baseline fields.  
Deps/integration/risk/study: cross-tool metadata compatibility check.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-fat32_mkdosfs_label1_mlabel_erase`
Purpose: mtools erase-label case.  
Key symbols/config: no label tags; type/uuid/version preserved.  
Deps/integration/risk/study: empty-label handling parity with other relabel tools.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-fat32_mkdosfs_label1_xp_erase`
Purpose: Windows XP erase behavior where boot label persists.  
Key symbols/config: only `LABEL_FATBOOT=label1`.  
Deps/integration/risk/study: demonstrates divergent on-disk label sources.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-fat32_mkdosfs_label1_xp_label2`
Purpose: XP relabel divergence case.  
Key symbols/config: `LABEL=LABEL2` while `LABEL_FATBOOT=label1`.  
Deps/integration/risk/study: important precedence edge case for user-visible label.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-fat32_mkdosfs_none`
Purpose: FAT32 formatted without initial label.  
Key symbols/config: no label fields; UUID/version present.  
Deps/integration/risk/study: baseline for unlabeled FAT volumes.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-fat32_mkdosfs_none_dosfslabel_NO_NAME`
Purpose: unlabeled image after `NO_NAME` operation still treated unlabeled.  
Key symbols/config: no label tags.  
Deps/integration/risk/study: verifies tool behavior interpretation.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-fat32_mkdosfs_none_dosfslabel_label1`
Purpose: adds boot-label only on previously unlabeled image.  
Key symbols/config: only `LABEL_FATBOOT=label1`.  
Deps/integration/risk/study: confirms partial label population path.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-fat32_mkdosfs_none_dosfslabel_label1_xp_label2`
Purpose: mixed-tool mutation sequence with conflicting labels.  
Key symbols/config: `LABEL=LABEL2`, `LABEL_FATBOOT=label1`.  
Deps/integration/risk/study: high-value regression case for label conflict resolution.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-fat32_mkdosfs_none_xp_label1`
Purpose: XP writes primary label on unlabeled image.  
Key symbols/config: `LABEL=LABEL1`, no FATBOOT label.  
Deps/integration/risk/study: complements FAT label-source matrix.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-fat32_mkdosfs_none_xp_label1_dosfslabel_label2`
Purpose: subsequent `dosfslabel` aligns both label stores to `label2`.  
Key symbols/config: `LABEL=label2`, `LABEL_FATBOOT=label2`.  
Deps/integration/risk/study: sequence-sensitive behavior test.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-fat32_xp_label1`
Purpose: XP-created FAT32 labeled baseline.  
Key symbols/config: `LABEL=LABEL1`, UUID/version.  
Deps/integration/risk/study: platform-specific baseline sample.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-fat32_xp_none`
Purpose: XP-created FAT32 unlabeled baseline.  
Key symbols/config: no label tags.  
Deps/integration/risk/study: control sample for XP behavior.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-fat32_xp_none_dosfslabel_label1`
Purpose: apply `dosfslabel` on XP-unlabeled volume.  
Key symbols/config: only `LABEL_FATBOOT=label1`.  
Deps/integration/risk/study: another source-precedence edge.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-fat32_xp_none_mlabel_label1`
Purpose: mtools relabel on XP-unlabeled FAT32.  
Key symbols/config: both `LABEL` and `LABEL_FATBOOT` become `LABEL1`.  
Deps/integration/risk/study: confirms tool-dependent write patterns.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-gfs2`
Purpose: validates GFS2 detection and cluster-style label parsing.  
Key symbols/config: `LABEL=mycluster:mygfs2`, `VERSION=1`.  
Deps/integration/risk/study: colon-containing label escaping and cluster fs typing.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-hfs`
Purpose: basic HFS signature/label test.  
Key symbols/config: `TYPE=hfs`, `LABEL=BBB`.  
Deps/integration/risk/study: minimal metadata path.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-hfsplus`
Purpose: HFS+ detection with block sizes and label.  
Key symbols/config: `TYPE=hfsplus`, `BLOCK_SIZE=4096`.  
Deps/integration/risk/study: distinguishes HFS vs HFS+ parser paths.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-hpfs`
Purpose: HPFS metadata extraction test.  
Key symbols/config: label with escaped space, UUID, `VERSION=2`.  
Deps/integration/risk/study: DOS/OS2-era fs parser stability.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-hpt37x-raid`
Purpose: HighPoint 37x RAID member detection.  
Key symbols/config: `TYPE=hpt37x_raid_member`, `USAGE=raid`.  
Deps/integration/risk/study: controller-specific RAID signature map.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-hpt45x-raid`
Purpose: HighPoint 45x RAID member detection.  
Key symbols/config: `TYPE=hpt45x_raid_member`.  
Deps/integration/risk/study: variant-specific magic detection.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-iso`
Purpose: ISO9660 baseline with long application ID and UUID timestamp style.  
Key symbols/config: `TYPE=iso9660`, `SYSTEM_ID`, `APPLICATION_ID`, `LABEL`, `UUID`.  
Deps/integration/risk/study: string escaping and ID truncation/normalization are risk points.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-iso-different-iso-joliet-label`
Purpose: verifies Joliet metadata preference when it differs from plain ISO fields.  
Key symbols/config: `LABEL=Joliet_Label`, `VERSION=Joliet Extension`, extra IDs.  
Deps/integration/risk/study: extension precedence logic is critical.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-iso-joliet`
Purpose: ISO9660 + Joliet extension recognition.  
Key symbols/config: long label, `VERSION=Joliet Extension`.  
Deps/integration/risk/study: ensures extension marker emission remains stable.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-iso-multi-genisoimage-0`
Purpose: first-session probe in multi-session ISO image.  
Key symbols/config: label `first_session`, specific UUID.  
Deps/integration/risk/study: depends on session-offset handling.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-iso-multi-genisoimage-174`
Purpose: second-session ISO probe at offset.  
Key symbols/config: label `second_session`.  
Deps/integration/risk/study: validates offset-indexed probe correctness.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-iso-multi-genisoimage-348`
Purpose: third-session ISO probe at later offset.  
Key symbols/config: label `third_session`.  
Deps/integration/risk/study: guards multi-session scanning logic across multiple offsets.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-iso-rr-joliet`
Purpose: combined Rock Ridge/Joliet image probe output expectation.  
Key symbols/config: `TYPE=iso9660`, `VERSION=Joliet Extension`, label from volume descriptor.  
Deps/integration/risk/study: extension interaction may change preferred tags.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-iso-unicode-long-label`
Purpose: stress test for unicode and very long ISO/Joliet identifiers.  
Key symbols/config: non-ASCII `Naïve...` fields in multiple IDs.  
Deps/integration/risk/study: truncation, encoding, and escaping regressions are primary risks.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-isw-raid`
Purpose: Intel Matrix Storage (isw) RAID member detection.  
Key symbols/config: `TYPE=isw_raid_member`, `VERSION=1.0.00`.  
Deps/integration/risk/study: controller metadata version parser.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-jbd`
Purpose: Journal block device signature test (ext journal).  
Key symbols/config: `TYPE=jbd`, `LOGUUID`, UUID/version, size fields.  
Deps/integration/risk/study: ensures journal is classified as `USAGE=other`, not filesystem.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-jfs`
Purpose: JFS metadata extraction baseline.  
Key symbols/config: `TYPE=jfs`, label, UUID, block size.  
Deps/integration/risk/study: standard filesystem probe path.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-jmicron-raid`
Purpose: JMicron RAID member detection.  
Key symbols/config: `TYPE=jmicron_raid_member`, `VERSION=0.1`.  
Deps/integration/risk/study: version formatting consistency.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-lsi-raid`
Purpose: LSI MegaRAID member signature test.  
Key symbols/config: `TYPE=lsi_mega_raid_member`.  
Deps/integration/risk/study: controller-specific probe mapping.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-luks1`
Purpose: LUKS1 container detection.  
Key symbols/config: `TYPE=crypto_LUKS`, `USAGE=crypto`, UUID, `VERSION=1`.  
Deps/integration/risk/study: crypto metadata extraction and version split.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-luks2`
Purpose: LUKS2 detection with label/subsystem tags.  
Key symbols/config: `LABEL`, `SUBSYSTEM`, UUID, `VERSION=2`.  
Deps/integration/risk/study: extended LUKS2 metadata compatibility.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-lvm2`
Purpose: LVM2 PV signature parsing.  
Key symbols/config: `TYPE=LVM2_member`, `USAGE=raid`, text UUID, version string.  
Deps/integration/risk/study: naming/usage classification for LVM remains intentionally RAID-like here.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-mdraid`
Purpose: Linux MD RAID (0.90) member baseline.  
Key symbols/config: `TYPE=linux_raid_member`, UUID, `VERSION=0.90.0`.  
Deps/integration/risk/study: major integration point for mdadm-related workflows.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-mdraid-1`
Purpose: MD RAID v1.2 metadata test with container/member UUID split.  
Key symbols/config: `LABEL`, `UUID`, `UUID_SUB`, `VERSION=1.2`.  
Deps/integration/risk/study: v1 metadata field mapping is critical for array member identity.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-minix-BE`
Purpose: Minix big-endian format detection.  
Key symbols/config: `TYPE=minix`, `ENDIANNESS=BIG`, `VERSION=1`.  
Deps/integration/risk/study: endian branch coverage.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-minix-LE`
Purpose: Minix little-endian format detection.  
Key symbols/config: `ENDIANNESS=LITTLE`.  
Deps/integration/risk/study: complements BE branch for parser symmetry.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-mpool`
Purpose: Mpool filesystem signature test.  
Key symbols/config: `TYPE=mpool`, label, UUID.  
Deps/integration/risk/study: niche filesystem detector coverage.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-netware`
Purpose: Netware NSS filesystem metadata recognition.  
Key symbols/config: `TYPE=nss`, UUID, `VERSION=43.02`.  
Deps/integration/risk/study: legacy fs parser stability.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-nilfs2`
Purpose: NILFS2 filesystem probe baseline.  
Key symbols/config: label, UUID, `VERSION=2`.  
Deps/integration/risk/study: standard fs metadata path.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-ntfs`
Purpose: NTFS detection with Unicode label.  
Key symbols/config: `TYPE=ntfs`, Cyrillic label, 16-hex UUID.  
Deps/integration/risk/study: UTF handling and NTFS serial formatting.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-nvidia-raid`
Purpose: NVIDIA RAID member detection.  
Key symbols/config: `TYPE=nvidia_raid_member`, `VERSION=100`.  
Deps/integration/risk/study: vendor metadata version parsing.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-ocfs2`
Purpose: OCFS2 probe baseline.  
Key symbols/config: label, UUID, `VERSION=0.90`.  
Deps/integration/risk/study: clustered filesystem metadata parser.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-promise-raid`
Purpose: Promise FastTrack RAID member detection.  
Key symbols/config: `TYPE=promise_fasttrack_raid_member`.  
Deps/integration/risk/study: hardware-RAID signature map coverage.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-reiser3`
Purpose: ReiserFS v3 probe expectation.  
Key symbols/config: `TYPE=reiserfs`, label/UUID, `VERSION=JR`.  
Deps/integration/risk/study: version token semantics are specific and fragile.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-reiser4`
Purpose: Reiser4 probe expectation.  
Key symbols/config: `TYPE=reiser4`, `VERSION=4`, label/UUID.  
Deps/integration/risk/study: separate parser path from reiser3.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-romfs`
Purpose: ROMFS minimal metadata check.  
Key symbols/config: label, size, `TYPE=romfs`.  
Deps/integration/risk/study: small image/size math edge case.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-scoutfs_data`
Purpose: ScoutFS data device signature probe.  
Key symbols/config: `TYPE=scoutfs_data`, `FSID`, UUID, `VERSION=2`.  
Deps/integration/risk/study: paired with meta device test; shared identity consistency matters.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-scoutfs_meta`
Purpose: ScoutFS metadata device signature probe.  
Key symbols/config: `TYPE=scoutfs_meta`, same `FSID`/UUID as data, larger block size.  
Deps/integration/risk/study: verifies role differentiation within same filesystem set.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-silicon-raid`
Purpose: Silicon Medley RAID member detection.  
Key symbols/config: `TYPE=silicon_medley_raid_member`, `VERSION=2.3`.  
Deps/integration/risk/study: vendor RAID decoder stability.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-small-fat32`
Purpose: FAT32-on-small-media detection case.  
Key symbols/config: FAT32 with label in both label fields.  
Deps/integration/risk/study: guards against misclassifying small media as FAT12/16.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-squashfs3`
Purpose: SquashFS v3 detection.  
Key symbols/config: `TYPE=squashfs3`, `VERSION=3.1`, little-endian.  
Deps/integration/risk/study: version-specific type naming behavior.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-squashfs4`
Purpose: SquashFS v4 detection.  
Key symbols/config: `TYPE=squashfs`, `VERSION=4.0`, large block size.  
Deps/integration/risk/study: type naming differs from v3 case.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-swap-luks`
Purpose: swap signature extracted from device that also may involve crypto workflows.  
Key symbols/config: `TYPE=swap`, version 1, UUID, size geometry.  
Deps/integration/risk/study: confirms correct swap classification despite potentially confusing context.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-swap0`
Purpose: legacy swap v0 minimal probe.  
Key symbols/config: `TYPE=swap`, `VERSION=0`.  
Deps/integration/risk/study: compatibility with old swap header formats.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-swap1`
Purpose: swap v1 full metadata case.  
Key symbols/config: endianness, label, UUID, size fields.  
Deps/integration/risk/study: canonical swap metadata emission.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-swap1-big`
Purpose: big-endian swap v1 detection.  
Key symbols/config: `ENDIANNESS=BIG`, larger block size and label.  
Deps/integration/risk/study: endian correctness and size conversion.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-tuxonice`
Purpose: hibernation image (`swsuspend`) signature test.  
Key symbols/config: `TYPE=swsuspend`, `VERSION=tuxonice`, UUID.  
Deps/integration/risk/study: ensures non-filesystem special signatures are recognized.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-ubi`
Purpose: UBI container metadata probe.  
Key symbols/config: `TYPE=ubi`, `USAGE=raid`, numeric UUID/version.  
Deps/integration/risk/study: classification may surprise (`raid`), so this locks expected behavior.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-ubifs`
Purpose: UBIFS filesystem probe.  
Key symbols/config: `TYPE=ubifs`, UUID, `VERSION=w4r0`, `FSSIZE`.  
Deps/integration/risk/study: flash-fs parser path and unusual version token handling.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-udf`
Purpose: baseline UDF detection with multiple identity tags.  
Key symbols/config: `TYPE=udf`, block size, label/logical volume/volume set IDs, `VERSION=1.02`.  
Deps/integration/risk/study: UDF has many optional descriptors; output selection is fragile.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-udf-bdr-2.60-nero`
Purpose: UDF 2.60 (BD-R style) as written by Nero.  
Key symbols/config: `APPLICATION_ID=Nero`, `VERSION=2.60`, UUID and label fields.  
Deps/integration/risk/study: version upgrades and vendor-specific descriptors.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-udf-cd-mkudfiso-20100208`
Purpose: UDF CD image generated by mkudfiso.  
Key symbols/config: `APPLICATION_ID=mkudfiso`, `VERSION=1.02`, label with escaped space.  
Deps/integration/risk/study: toolchain-specific descriptors and missing UUID in output.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-udf-cd-nero-6`
Purpose: UDF CD from Nero 6.  
Key symbols/config: `VERSION=2.01`, UUID, `VOLUME_SET_ID`, label fields.  
Deps/integration/risk/study: cross-vendor field consistency.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-udf-hdd-macosx-2.60-4096`
Purpose: macOS newfs_udf on HDD, 4K block case.  
Key symbols/config: `APPLICATION_ID=Mac OS X ...`, publisher/volume set strings, `VERSION=2.60`.  
Deps/integration/risk/study: long mixed-format descriptor parsing.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-udf-hdd-mkudffs-1.0.0-1`
Purpose: older mkudffs 1.0.0 output sample 1.  
Key symbols/config: `PUBLISHER_ID=...1.0.0b2`, `VOLUME_SET_ID=54aeb252LinuxUDF`.  
Deps/integration/risk/study: historical generator quirks.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-udf-hdd-mkudffs-1.0.0-2`
Purpose: mkudffs 1.0.0 sample with odd/non-printable volume-set bytes.  
Key symbols/config: malformed-looking `ID_FS_VOLUME_SET_ID` content.  
Deps/integration/risk/study: robustness against invalid/legacy descriptor encoding.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-udf-hdd-mkudffs-1.3-1`
Purpose: mkudffs 1.3 sample at 512-byte block.  
Key symbols/config: `PUBLISHER_ID=...1.3`, `VERSION=2.01`.  
Deps/integration/risk/study: regression coverage across mkudffs versions.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-udf-hdd-mkudffs-1.3-2`
Purpose: mkudffs 1.3 sample at 2048-byte block.  
Key symbols/config: same tag set, block-size variation.  
Deps/integration/risk/study: block-size-dependent descriptor offsets.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-udf-hdd-mkudffs-1.3-3`
Purpose: mkudffs 1.3 sample with mojibake-like label bytes.  
Key symbols/config: `LABEL=Ã¿` and matching logical/volume IDs.  
Deps/integration/risk/study: encoding boundary test for UTF-8/byte interpretation.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-udf-hdd-mkudffs-1.3-4`
Purpose: mkudffs 1.3 with 1024-byte block.  
Key symbols/config: standard label/UUID fields.  
Deps/integration/risk/study: descriptor scanning across non-default block sizes.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-udf-hdd-mkudffs-1.3-5`
Purpose: mkudffs 1.3 with 4096-byte block.  
Key symbols/config: block-size 4096 variant.  
Deps/integration/risk/study: complements 512/1024/2048 variants.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-udf-hdd-mkudffs-1.3-6`
Purpose: mkudffs 1.3 with max-ish length label.  
Key symbols/config: long `AAAAAAAA...` label in several fields.  
Deps/integration/risk/study: tests truncation/length limits.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-udf-hdd-mkudffs-1.3-7`
Purpose: mkudffs 1.3 sample with custom label and 4096 block.  
Key symbols/config: label `Label4096`, standard UDF IDs.  
Deps/integration/risk/study: routine variant to keep parser breadth.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-udf-hdd-mkudffs-1.3-8`
Purpose: mkudffs 1.3 sample with `VERSION=1.50`.  
Key symbols/config: version downgrade case vs typical `2.01`.  
Deps/integration/risk/study: UDF version parsing across older revisions.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-udf-hdd-mkudffs-2.2`
Purpose: mkudffs 2.2 sample with emoji label.  
Key symbols/config: `LABEL=😀`, `PUBLISHER_ID=...2.2`, `VERSION=2.01`.  
Deps/integration/risk/study: modern Unicode handling in UDF strings.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-udf-hdd-udfclient-0.7.5`
Purpose: UDF toolkit/client generated media sample 0.7.5.  
Key symbols/config: `APPLICATION_ID=UDFtoolkit`, UUID/version, different `VOLUME_ID`.  
Deps/integration/risk/study: third-party generator compatibility.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-udf-hdd-udfclient-0.7.7`
Purpose: UDF toolkit/client sample 0.7.7.  
Key symbols/config: similar to 0.7.5 with different UUID/volume IDs.  
Deps/integration/risk/study: ensures behavior stability across close tool versions.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-udf-hdd-win7`
Purpose: Windows 7-written UDF sample.  
Key symbols/config: `APPLICATION_ID=Microsoft Windows`, label and volume-set naming pattern.  
Deps/integration/risk/study: platform-specific descriptor semantics.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-udf-multi-genisoimage-0`
Purpose: first-session in multi-session UDF from genisoimage.  
Key symbols/config: label/logical-volume `first_session`, UUID/version 1.02.  
Deps/integration/risk/study: session offset handling for UDF.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-udf-multi-genisoimage-417`
Purpose: second-session UDF probe at offset 417.  
Key symbols/config: `second_session` fields.  
Deps/integration/risk/study: same multi-session scanning path.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-udf-multi-genisoimage-834`
Purpose: third-session UDF probe at offset 834.  
Key symbols/config: `third_session` fields.  
Deps/integration/risk/study: validates repeated offset progression behavior.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-udf-multi-mkudffs-0`
Purpose: multi-session UDF generated by mkudffs, first session.  
Key symbols/config: `PUBLISHER_ID=...2.2`, label `first_session`.  
Deps/integration/risk/study: cross-tool multi-session handling.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-udf-multi-mkudffs-320`
Purpose: mkudffs multi-session second session.  
Key symbols/config: label `second_session`.  
Deps/integration/risk/study: offset-based probe regression coverage.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-udf-multi-mkudffs-640`
Purpose: mkudffs multi-session third session.  
Key symbols/config: label `third_session`.  
Deps/integration/risk/study: confirms session-specific IDs are selected correctly.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-ufs`
Purpose: UFS little-endian v2 detection.  
Key symbols/config: `TYPE=ufs`, `ENDIANNESS=LITTLE`, UUID, `VERSION=2`.  
Deps/integration/risk/study: BSD filesystem parser path.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-vdo`
Purpose: VDO metadata container detection.  
Key symbols/config: `TYPE=vdo`, `USAGE=other`, UUID.  
Deps/integration/risk/study: non-filesystem classification lock.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-via-raid`
Purpose: VIA RAID member recognition.  
Key symbols/config: `TYPE=via_raid_member`, `VERSION=1`.  
Deps/integration/risk/study: vendor RAID signature table coverage.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-vmfs`
Purpose: VMware VMFS filesystem probe.  
Key symbols/config: `TYPE=VMFS`, label, UUID, `VERSION=31`.  
Deps/integration/risk/study: case-sensitive type string and version mapping.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-vmfs_volume`
Purpose: VMFS volume-member (raid-like component) detection.  
Key symbols/config: `TYPE=VMFS_volume_member`, UUID + `UUID_SUB`, `VERSION=3`.  
Deps/integration/risk/study: distinguishes full VMFS fs from member metadata.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-vxfs-be`
Purpose: Veritas VxFS big-endian signature test.  
Key symbols/config: `TYPE=vxfs`, `ENDIANNESS=BIG`, `VERSION=3`.  
Deps/integration/risk/study: endian branch validation.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-vxfs-le`
Purpose: Veritas VxFS little-endian signature test.  
Key symbols/config: `ENDIANNESS=LITTLE`.  
Deps/integration/risk/study: paired with BE for parser symmetry.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-xfs`
Purpose: XFS classic-format metadata probe.  
Key symbols/config: label, UUID, size fields, `TYPE=xfs`.  
Deps/integration/risk/study: common Linux fs path; geometry and UUID extraction are key.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-xfs-log`
Purpose: external XFS log device recognition.  
Key symbols/config: `TYPE=xfs_external_log`, `LOGUUID`, `USAGE=other`.  
Deps/integration/risk/study: prevents misclassification as mountable filesystem.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-xfs-v5`
Purpose: XFS v5 metadata variant baseline.  
Key symbols/config: `TYPE=xfs`, different size fields/UUID, v5 image characteristics.  
Deps/integration/risk/study: parser compatibility across XFS generations.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-zfs`
Purpose: ZFS member detection with pool/device identifiers.  
Key symbols/config: `TYPE=zfs_member`, numeric `UUID` + `UUID_SUB`, label, `VERSION=8`.  
Deps/integration/risk/study: numeric-ID formatting and endianness handling.

### `sources/base-system/util-linux/tests/expected/blkid/low-probe-zonefs`
Purpose: Zonefs detection minimal fields.  
Key symbols/config: block/fsblock size and `TYPE=zonefs`.  
Deps/integration/risk/study: simple signature smoke test for newer fs type.

### `sources/base-system/util-linux/tests/expected/blkid/lowprobe-pt-atari-primary`
Purpose: partition-table probe output for Atari primary layout.  
Key symbols/config: header (`PT: atari`) + partition line format `#n: start size type`.  
Deps/integration/risk/study: validates lowprobe PT printer formatting and parser coverage.

### `sources/base-system/util-linux/tests/expected/blkid/lowprobe-pt-atari-xgm`
Purpose: Atari XGM variant with split partitions.  
Key symbols/config: two partitions in expected table listing.  
Deps/integration/risk/study: checks multi-entry decoding in Atari scheme.

### `sources/base-system/util-linux/tests/expected/blkid/lowprobe-pt-bsd`
Purpose: BSD disklabel partition-table probing expectation.  
Key symbols/config: `PT: bsd`, nonzero offset, partition IDs `0x7`.  
Deps/integration/risk/study: nested/offset table handling.

### `sources/base-system/util-linux/tests/expected/blkid/lowprobe-pt-dasd-cdl`
Purpose: DASD CDL partition table recognition.  
Key symbols/config: `PT: dasd`, hex disk id, named native partitions.  
Deps/integration/risk/study: s390-specific path and name decoding.

### `sources/base-system/util-linux/tests/expected/blkid/lowprobe-pt-dasd-ldl`
Purpose: DASD LDL layout detection.  
Key symbols/config: single partition entry under `PT: dasd`.  
Deps/integration/risk/study: alternate DASD format branch coverage.

### `sources/base-system/util-linux/tests/expected/blkid/lowprobe-pt-dos+bsd`
Purpose: DOS MBR plus BSD-in-MBR nested partition reporting.  
Key symbols/config: primary entries and derived freebsd slices `#5/#6`.  
Deps/integration/risk/study: hybrid table interpretation is fragile.

### `sources/base-system/util-linux/tests/expected/blkid/lowprobe-pt-gpt`
Purpose: GPT partition table detailed probe output.  
Key symbols/config: GPT disk UUID, per-partition name/UUID/type GUID.  
Deps/integration/risk/study: GUID parsing and ordering stability are critical.

### `sources/base-system/util-linux/tests/expected/blkid/lowprobe-pt-sgi`
Purpose: SGI partition table probing.  
Key symbols/config: `PT: sgi`, entries including special numbers (`#9`, `#11`).  
Deps/integration/risk/study: nonstandard slot semantics coverage.

### `sources/base-system/util-linux/tests/expected/blkid/lowprobe-pt-sun`
Purpose: Sun partition table probing.  
Key symbols/config: `PT: sun` with two partitions and type codes.  
Deps/integration/risk/study: legacy partition map decoder stability.

### `sources/base-system/util-linux/tests/expected/blkid/mbr-wholedisk-fake-vfat`
Purpose: ensures blkid reports DOS partition table on whole-disk image that may look like vfat.  
Key symbols/config: `ID_PART_TABLE_TYPE=dos`, `ID_PART_TABLE_UUID`.  
Deps/integration/risk/study: signature precedence (PT vs FS) is the core behavior.

### `sources/base-system/util-linux/tests/expected/blkid/md-raid0-whole`
Purpose: end-to-end mdraid0 whole-disk scenario with partition creation and member probing.  
Key symbols/config: scripted fdisk transcript + member outputs (`linux_raid_member`, `0.90.0`).  
Deps/integration/risk/study: integration across md, fdisk, blkid; output normalization (`<removed>`) avoids env noise.

### `sources/base-system/util-linux/tests/expected/blkid/md-raid1-part`
Purpose: mdraid1-on-partitions scenario with both partition and RAID metadata in results.  
Key symbols/config: `ID_PART_TABLE_*`, `ID_PART_ENTRY_*`, RAID UUID placeholders (`__ts_*`).  
Deps/integration/risk/study: cross-layer metadata merge is complex; placeholder substitution must stay consistent.

### `sources/base-system/util-linux/tests/expected/blkid/md-raid1-whole`
Purpose: mdraid1 whole-disk flow similar to raid0 case.  
Key symbols/config: fdisk transcript + probe outputs for both members.  
Deps/integration/risk/study: regression guard for lifecycle/probing around md device teardown.

### `sources/base-system/util-linux/tests/expected/blkid/offset`
Purpose: validates probing at specific offsets/partitions after GPT scripting and ext2 creation.  
Key symbols/config: parted/sfdisk-style transcript plus ext2 `ID_FS_*` tags.  
Deps/integration/risk/study: offset math and selecting the intended partition are key.

### `sources/base-system/util-linux/tests/expected/blkid/options-label`
Purpose: expected success marker for label-related CLI option test.  
Key symbols/config: literal `ok`.  
Deps/integration/risk/study: harness-level pass/fail sentinel.

### `sources/base-system/util-linux/tests/expected/blkid/options-label copy`
Purpose: duplicate/variant of options-label expectation.  
Key symbols/config: literal `ok`.  
Deps/integration/risk/study: likely guards alternate path with same semantic outcome.

### `sources/base-system/util-linux/tests/expected/blkid/options-list-filesystems`
Purpose: validates `--list-filesystems` filtering output.  
Key symbols/config: expected line `swap`.  
Deps/integration/risk/study: depends on compiled-in filesystem table and test filter context.

### `sources/base-system/util-linux/tests/expected/blkid/options-list-one`
Purpose: single-entry list option behavior sentinel.  
Key symbols/config: `ok`.  
Deps/integration/risk/study: catches option parser regressions.

### `sources/base-system/util-linux/tests/expected/blkid/options-match-tag`
Purpose: verifies tag-matching option returns expected token.  
Key symbols/config: `UL_TS_SWAPIMG`.  
Deps/integration/risk/study: tag lookup and match logic.

### `sources/base-system/util-linux/tests/expected/blkid/options-match-token`
Purpose: validates token-matching option success path.  
Key symbols/config: `ok`.  
Deps/integration/risk/study: token parser/filter behavior.

### `sources/base-system/util-linux/tests/expected/blkid/options-match-types`
Purpose: validates type filter matching.  
Key symbols/config: `ok`.  
Deps/integration/risk/study: FS-type filter semantics.

### `sources/base-system/util-linux/tests/expected/blkid/output-device-cache`
Purpose: output mode test (`device`) using cached data path.  
Key symbols/config: expected device name only.  
Deps/integration/risk/study: formatting parity between probe and cache modes.

### `sources/base-system/util-linux/tests/expected/blkid/output-device-probe`
Purpose: output mode test (`device`) using direct probe.  
Key symbols/config: same `blkid-output.img` value.  
Deps/integration/risk/study: confirms mode consistency regardless source backend.

### `sources/base-system/util-linux/tests/expected/blkid/output-export-cache`
Purpose: export-format cache output test.  
Key symbols/config: `DEVNAME`, `LABEL`, `TYPE` only.  
Deps/integration/risk/study: cache may omit probe-only fields; this difference is intentional.

### `sources/base-system/util-linux/tests/expected/blkid/output-export-probe`
Purpose: export-format direct probe output with full metadata.  
Key symbols/config: adds `FSSIZE`, `VERSION`, `ENDIANNESS`, `USAGE`.  
Deps/integration/risk/study: verifies richer probe path vs cache path.

### `sources/base-system/util-linux/tests/expected/blkid/output-full-cache`
Purpose: full human-readable single-line cache format.  
Key symbols/config: `LABEL="..." TYPE="cramfs"` quoting behavior.  
Deps/integration/risk/study: quoting/escaping stability for special chars.

### `sources/base-system/util-linux/tests/expected/blkid/output-full-probe`
Purpose: full human-readable single-line probe format with all tags.  
Key symbols/config: includes `FSSIZE VERSION ENDIANNESS USAGE`.  
Deps/integration/risk/study: ordering and quoting are regression-sensitive.

### `sources/base-system/util-linux/tests/expected/blkid/output-json-cache`
Purpose: JSON output mode using cache data.  
Key symbols/config: object keys `device,label,type`.  
Deps/integration/risk/study: JSON escaping/unicode correctness and stable key naming.

### `sources/base-system/util-linux/tests/expected/blkid/output-json-probe`
Purpose: JSON output mode with probe-complete fields.  
Key symbols/config: adds `fssize,version,endianness,usage`.  
Deps/integration/risk/study: schema differences between cache/probe must be deliberate.

### `sources/base-system/util-linux/tests/expected/blkid/output-udev-cache`
Purpose: udev-key output from cache path.  
Key symbols/config: `ID_FS_LABEL`, `_ENC`, `ID_FS_TYPE`.  
Deps/integration/risk/study: newline replacement (`_`) and escape encoding logic.

### `sources/base-system/util-linux/tests/expected/blkid/output-udev-probe`
Purpose: udev-key output from probe path with full fields.  
Key symbols/config: adds `ID_FS_FSSIZE`, `VERSION`, `ENDIANNESS`, `USAGE`.  
Deps/integration/risk/study: parity with export/full/json expectations.

### `sources/base-system/util-linux/tests/expected/blkid/output-value-cache`
Purpose: value-only output mode from cache for selected tags.  
Key symbols/config: raw multiline values including embedded newline in label.  
Deps/integration/risk/study: line-splitting edge cases are key.

### `sources/base-system/util-linux/tests/expected/blkid/output-value-probe`
Purpose: value-only output mode from probe with more selected fields.  
Key symbols/config: values for label, size, version, endianness, type, usage.  
Deps/integration/risk/study: selected-tag ordering and newline-safe emission.

### `sources/base-system/util-linux/tests/expected/blkid/pt-details`
Purpose: setup transcript for partition detail tests (GPT creation).  
Key symbols/config: scripted tool output, final partition table state.  
Deps/integration/risk/study: acts as fixture for subsequent `pt-details-show` validation.

### `sources/base-system/util-linux/tests/expected/blkid/pt-details-show`
Purpose: validates `PART_ENTRY_*` detail reporting per partition.  
Key symbols/config: scheme/name/uuid/type/number/offset/size/disk fields.  
Deps/integration/risk/study: placeholder masking (`<removed>`) indicates value-shape, not exact content.

### `sources/base-system/util-linux/tests/expected/blkid/topology-disk`
Purpose: validates topology metadata on whole disk device.  
Key symbols/config: `ID_FS_DISKSEQ`, logical/physical/min I/O sizes.  
Deps/integration/risk/study: depends on sysfs topology exposure; sequence masked as `S`.

### `sources/base-system/util-linux/tests/expected/blkid/topology-partition`
Purpose: validates topology metadata on partition device.  
Key symbols/config: same `ID_IOLIMIT_*` fields as disk case.  
Deps/integration/risk/study: ensures partition path inherits/reflects device topology consistently.

### `sources/base-system/util-linux/tests/expected/blkid/usages-crypto`
Purpose: checks `USAGE=crypto` filtering/output behavior using LUKS2 sample.  
Key symbols/config: type/version/uuid/label/subsystem fields.  
Deps/integration/risk/study: usage classifier correctness affects query results.

### `sources/base-system/util-linux/tests/expected/blkid/usages-filesystem`
Purpose: checks `USAGE=filesystem` output using ext4 sample.  
Key symbols/config: full ext4 metadata set and usage tag.  
Deps/integration/risk/study: baseline for filesystem usage grouping.

### `sources/base-system/util-linux/tests/expected/blkid/usages-other`
Purpose: checks `USAGE=other` classification using swap v0 sample.  
Key symbols/config: `TYPE=swap`, `VERSION=0`, `USAGE=other`.  
Deps/integration/risk/study: confirms swap is not grouped under filesystem/crypto.

### `sources/base-system/util-linux/tests/expected/blkid/usages-raid`
Purpose: checks `USAGE=raid` classification using mdraid sample.  
Key symbols/config: `TYPE=linux_raid_member`, UUID/version.  
Deps/integration/risk/study: usage filtering correctness for RAID-member signatures.

