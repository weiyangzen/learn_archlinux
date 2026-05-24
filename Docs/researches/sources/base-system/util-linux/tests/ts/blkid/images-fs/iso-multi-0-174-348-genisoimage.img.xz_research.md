# Research: sources/base-system/util-linux/tests/ts/blkid/images-fs/iso-multi-0-174-348-genisoimage.img.xz

Source group: `group-009397-0d6e7281924f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `hfs.img.xz`
- **Purpose:** HFS signature fixture for `blkid` low-level probing.
- **Important symbols/config:** `ID_FS_TYPE=hfs`, `ID_FS_USAGE=filesystem`, label `BBB`.
- **Dependencies:** `xz` decompression + `blkid --probe --output udev`.
- **Integration role:** `ts/blkid/low-probe` subtest `hfs` (`expected/blkid/low-probe-hfs`).
- **Risks / study notes:** Binary fixture only; assertions are in expected udev keys, not in the blob itself.

### `hfsplus.img.xz`
- **Purpose:** HFS+ detection fixture.
- **Important symbols/config:** `ID_FS_TYPE=hfsplus`, usage `filesystem`, block size `4096`, label `123456789ABCDE`.
- **Dependencies:** Same low-probe harness path.
- **Integration role:** Subtest `hfsplus` (`low-probe-hfsplus`).
- **Risks / study notes:** Good example of FS metadata richness beyond type (block size + label).

### `hpfs.img.xz`
- **Purpose:** HPFS signature coverage.
- **Important symbols/config:** `ID_FS_TYPE=hpfs`, usage `filesystem`, UUID `3BC2-32D5`, version `2`.
- **Dependencies:** `low-probe` pipeline.
- **Integration role:** Subtest `hpfs`.
- **Risks / study notes:** Includes encoded label variant (`P01\x20S16A`) worth checking parser escaping.

### `hpt37x-raid.img.xz`
- **Purpose:** HighPoint 37x RAID member detection.
- **Important symbols/config:** `ID_FS_TYPE=hpt37x_raid_member`, `ID_FS_USAGE=raid`.
- **Dependencies:** `blkid` RAID superblock probing.
- **Integration role:** Subtest `hpt37x-raid`.
- **Risks / study notes:** Distinguishes vendor RAID member types (not generic md/LVM).

### `hpt45x-raid.img.xz`
- **Purpose:** HighPoint 45x RAID member fixture.
- **Important symbols/config:** `ID_FS_TYPE=hpt45x_raid_member`, usage `raid`.
- **Dependencies:** Same as above.
- **Integration role:** Subtest `hpt45x-raid`.
- **Risks / study notes:** Close sibling of hpt37x; guards against type-collision regressions.

### `iso-different-iso-joliet-label.img.xz`
- **Purpose:** ISO9660/Joliet with differing label metadata.
- **Important symbols/config:** `ID_FS_TYPE=iso9660`, `ID_FS_VERSION=Joliet Extension`, label resolved to `Joliet_Label`.
- **Dependencies:** ISO parser path in `blkid`.
- **Integration role:** Subtest `iso-different-iso-joliet-label`.
- **Risks / study notes:** Validates precedence/selection rules when ISO and Joliet fields differ.

### `iso-joliet.img.xz`
- **Purpose:** ISO9660 with Joliet extension and long label.
- **Important symbols/config:** `ID_FS_TYPE=iso9660`, `ID_FS_VERSION=Joliet Extension`, long label preserved.
- **Dependencies:** ISO/Joliet probe code.
- **Integration role:** Subtest `iso-joliet`.
- **Risks / study notes:** Regression-sensitive for long-label decoding/escaping.

### `iso-multi-0-174-348-genisoimage.img.xz`
- **Purpose:** Multi-session ISO fixture.
- **Important symbols/config:** Session offsets parsed from filename; `low-probe` uses `--hint session_offset=$((off*2048))`.
- **Dependencies:** Filename-driven session logic in `ts/blkid/low-probe`.
- **Integration role:** Subtests `iso-multi-genisoimage-0`, `-174`, `-348`.
- **Risks / study notes:** Test coupling to filename convention is intentional but brittle if naming changes.

### `iso-rr-joliet.img.xz`
- **Purpose:** ISO with Rock Ridge/Joliet-related metadata.
- **Important symbols/config:** `ID_FS_TYPE=iso9660`, usage `filesystem`, `ID_FS_VERSION=Joliet Extension`.
- **Dependencies:** ISO probing.
- **Integration role:** Subtest `iso-rr-joliet`.
- **Risks / study notes:** Ensures mixed-extension media still reports stable type/version fields.

### `iso-unicode-long-label.img.xz`
- **Purpose:** Unicode + very long Joliet text fields.
- **Important symbols/config:** UTF-8-like fields preserved in escaped output; `ID_FS_TYPE=iso9660`, Joliet version.
- **Dependencies:** Encoding/escaping behavior in udev output.
- **Integration role:** Subtest `iso-unicode-long-label`.
- **Risks / study notes:** High-value for i18n regressions and truncation bugs.

### `iso.img.xz`
- **Purpose:** Baseline ISO9660 fixture.
- **Important symbols/config:** `ID_FS_TYPE=iso9660`, label `IsoVolumeName`, usage `filesystem`.
- **Dependencies:** Core ISO superblock detection.
- **Integration role:** Subtest `iso`.
- **Risks / study notes:** Baseline control for richer ISO variants.

### `isw-raid.img.xz`
- **Purpose:** Intel Matrix/ISW RAID member detection.
- **Important symbols/config:** `ID_FS_TYPE=isw_raid_member`, usage `raid`, version `1.0.00`.
- **Dependencies:** RAID signature path.
- **Integration role:** Subtest `isw-raid`.
- **Risks / study notes:** Vendor RAID parsing often breaks with endian/version assumptions.

### `jbd.img.xz`
- **Purpose:** JBD journal signature (not a regular filesystem).
- **Important symbols/config:** `ID_FS_TYPE=jbd`, `ID_FS_USAGE=other`.
- **Dependencies:** Non-filesystem “other” usage classification.
- **Integration role:** Subtest `jbd`.
- **Risks / study notes:** Important boundary between mountable FS vs journal components.

### `jfs.img.xz`
- **Purpose:** JFS filesystem probing fixture.
- **Important symbols/config:** `ID_FS_TYPE=jfs`, usage `filesystem`, label `test-jfs`.
- **Dependencies:** JFS probe module.
- **Integration role:** Subtest `jfs`.
- **Risks / study notes:** Tracks label/UUID extraction correctness.

### `jmicron-raid.img.xz`
- **Purpose:** JMicron RAID member signature.
- **Important symbols/config:** `ID_FS_TYPE=jmicron_raid_member`, usage `raid`, version `0.1`.
- **Dependencies:** Vendor RAID detection.
- **Integration role:** Subtest `jmicron-raid`.
- **Risks / study notes:** Prevents fallback misclassification as unknown/raw.

### `lsi-raid.img.xz`
- **Purpose:** LSI MegaRAID member fixture.
- **Important symbols/config:** `ID_FS_TYPE=lsi_mega_raid_member`, usage `raid`.
- **Dependencies:** RAID probe coverage.
- **Integration role:** Subtest `lsi-raid`.
- **Risks / study notes:** Helps keep per-vendor RAID IDs stable for udev consumers.

### `luks1.img.xz`
- **Purpose:** LUKS1 crypto container detection.
- **Important symbols/config:** `ID_FS_TYPE=crypto_LUKS`, `ID_FS_USAGE=crypto`, `ID_FS_VERSION=1`.
- **Dependencies:** Crypto probing path.
- **Integration role:** Subtest `luks1`.
- **Risks / study notes:** Must not be misreported as plaintext filesystem.

### `luks2.img.xz`
- **Purpose:** LUKS2 fixture with label/subsystem metadata.
- **Important symbols/config:** `ID_FS_TYPE=crypto_LUKS`, usage `crypto`, version `2`, label/subsystem present.
- **Dependencies:** LUKS2 metadata parser.
- **Integration role:** Subtest `luks2`; also used by `ts/blkid/usages` for `--usages crypto`.
- **Risks / study notes:** Critical for `--usages` filtering semantics and crypto policy tooling.

### `lvm2.img.xz`
- **Purpose:** LVM2 physical volume/member detection.
- **Important symbols/config:** `ID_FS_TYPE=LVM2_member`, usage `raid`, version `LVM2 001`.
- **Dependencies:** LVM signature parsing.
- **Integration role:** Subtest `lvm2`.
- **Risks / study notes:** “usage=raid” is intentional libblkid taxonomy; easy to misinterpret.

### `mdraid-1.img.xz`
- **Purpose:** Linux MD RAID v1.2 member fixture.
- **Important symbols/config:** `ID_FS_TYPE=linux_raid_member`, usage `raid`, `ID_FS_VERSION=1.2`, UUID_SUB present.
- **Dependencies:** MD superblock v1 parser.
- **Integration role:** Subtest `mdraid-1`.
- **Risks / study notes:** Complements legacy mdraid fixture; version handling is regression-prone.

### `mdraid.img.xz`
- **Purpose:** Linux MD RAID legacy member fixture.
- **Important symbols/config:** `ID_FS_TYPE=linux_raid_member`, usage `raid`, version `0.90.0`.
- **Dependencies:** MD legacy parser.
- **Integration role:** Subtest `mdraid`; also used by `ts/blkid/usages` for `--usages raid`.
- **Risks / study notes:** `usages` test depends on this exact classification.

### `minix-BE.img.xz`
- **Purpose:** Minix FS big-endian variant.
- **Important symbols/config:** `ID_FS_TYPE=minix`, `ID_FS_ENDIANNESS=BIG`, usage `filesystem`.
- **Dependencies:** Endianness-aware Minix probing.
- **Integration role:** Subtest `minix-BE`.
- **Risks / study notes:** Catches byte-order bugs in signature and field decoding.

### `minix-LE.img.xz`
- **Purpose:** Minix FS little-endian variant.
- **Important symbols/config:** `ID_FS_TYPE=minix`, `ID_FS_ENDIANNESS=LITTLE`.
- **Dependencies:** Minix parser.
- **Integration role:** Subtest `minix-LE`.
- **Risks / study notes:** Pairs with BE image to validate endian branch coverage.

### `mpool.img.xz`
- **Purpose:** mpool filesystem signature fixture.
- **Important symbols/config:** `ID_FS_TYPE=mpool`, usage `filesystem`, label `mp1`.
- **Dependencies:** Less-common filesystem probe support.
- **Integration role:** Subtest `mpool`.
- **Risks / study notes:** Niche formats are easy to regress when refactoring probe tables.

### `netware.img.xz`
- **Purpose:** NetWare NSS filesystem detection.
- **Important symbols/config:** `ID_FS_TYPE=nss`, usage `filesystem`, version `43.02`.
- **Dependencies:** NSS probe path.
- **Integration role:** Subtest `netware`.
- **Risks / study notes:** Protects rare enterprise FS compatibility.

### `nilfs2.img.xz`
- **Purpose:** NILFS2 filesystem fixture.
- **Important symbols/config:** `ID_FS_TYPE=nilfs2`, usage `filesystem`, version `2`, label `test-nilfs2`.
- **Dependencies:** NILFS2 signature parser.
- **Integration role:** Subtest `nilfs2`.
- **Risks / study notes:** Includes UUID/label checks, not just type.

### `ntfs.img.xz`
- **Purpose:** NTFS probing, including Unicode label behavior.
- **Important symbols/config:** `ID_FS_TYPE=ntfs`, usage `filesystem`, Unicode label `Новый том`.
- **Dependencies:** NTFS parser + output escaping/encoding.
- **Integration role:** Subtest `ntfs`.
- **Risks / study notes:** Strong i18n regression detector for label handling.

### `nvidia-raid.img.xz`
- **Purpose:** NVIDIA RAID member fixture.
- **Important symbols/config:** `ID_FS_TYPE=nvidia_raid_member`, usage `raid`, version `100`.
- **Dependencies:** Vendor RAID probe.
- **Integration role:** Subtest `nvidia-raid`.
- **Risks / study notes:** Guards vendor-specific member detection stability.

### `ocfs2.img.xz`
- **Purpose:** OCFS2 filesystem probing fixture.
- **Important symbols/config:** `ID_FS_TYPE=ocfs2`, usage `filesystem`, version `0.90`, label `test-ocfs2`.
- **Dependencies:** OCFS2 parser.
- **Integration role:** Subtest `ocfs2`.
- **Risks / study notes:** Cluster FS metadata parsing can drift; UUID/label fields matter.

### `promise-raid.img.xz`
- **Purpose:** Promise FastTrack RAID member detection.
- **Important symbols/config:** `ID_FS_TYPE=promise_fasttrack_raid_member`, usage `raid`.
- **Dependencies:** RAID member probe table.
- **Integration role:** Subtest `promise-raid`.
- **Risks / study notes:** Ensures no false positive as plain filesystem.

### `reiser3.img.xz`
- **Purpose:** ReiserFS v3 fixture.
- **Important symbols/config:** `ID_FS_TYPE=reiserfs`, usage `filesystem`, version `JR`, label `TESTREISER`.
- **Dependencies:** Reiser parser.
- **Integration role:** Subtest `reiser3`.
- **Risks / study notes:** Distinguishes reiser3 vs reiser4 correctly.

### `reiser4.img.xz`
- **Purpose:** Reiser4 fixture.
- **Important symbols/config:** `ID_FS_TYPE=reiser4`, usage `filesystem`, version `4`.
- **Dependencies:** Reiser4 probe path.
- **Integration role:** Subtest `reiser4`.
- **Risks / study notes:** Useful for preventing cross-detection with reiser3.

### `romfs.img.xz`
- **Purpose:** ROMFS minimal filesystem detection.
- **Important symbols/config:** `ID_FS_TYPE=romfs`, usage `filesystem`, small FS size field present.
- **Dependencies:** ROMFS probe.
- **Integration role:** Subtest `romfs`.
- **Risks / study notes:** Tiny images can expose boundary/size parsing bugs.

### `scoutfs_data.img.xz`
- **Purpose:** ScoutFS data-device signature fixture.
- **Important symbols/config:** `ID_FS_TYPE=scoutfs_data`, usage `filesystem`, shared `ID_FS_FSID`.
- **Dependencies:** ScoutFS-specific probe logic.
- **Integration role:** Subtest `scoutfs_data`.
- **Risks / study notes:** Must remain distinguishable from metadata device fixture.

### `scoutfs_meta.img.xz`
- **Purpose:** ScoutFS metadata-device fixture.
- **Important symbols/config:** `ID_FS_TYPE=scoutfs_meta`, usage `filesystem`, larger block size (`65536`), same FSID as data.
- **Dependencies:** ScoutFS probing.
- **Integration role:** Subtest `scoutfs_meta`.
- **Risks / study notes:** Critical pair-test with `scoutfs_data` for correct role classification.

### `silicon-raid.img.xz`
- **Purpose:** Silicon Image Medley RAID member fixture.
- **Important symbols/config:** `ID_FS_TYPE=silicon_medley_raid_member`, usage `raid`, version `2.3`.
- **Dependencies:** RAID probe table.
- **Integration role:** Subtest `silicon-raid`.
- **Risks / study notes:** Vendor-string/type stability matters for downstream udev rules.

### `small-fat32.img.xz`
- **Purpose:** Small FAT32/VFAT detection fixture.
- **Important symbols/config:** `ID_FS_TYPE=vfat`, usage `filesystem`, `ID_FS_VERSION=FAT32`, FAT boot label fields.
- **Dependencies:** FAT parser.
- **Integration role:** Subtest `small-fat32`.
- **Risks / study notes:** Good coverage for FAT label dual fields and small-volume edge cases.

### `squashfs3.img.xz`
- **Purpose:** SquashFS v3 detection fixture.
- **Important symbols/config:** `ID_FS_TYPE=squashfs3`, usage `filesystem`, version `3.1`.
- **Dependencies:** SquashFS parser with legacy version support.
- **Integration role:** Subtest `squashfs3`.
- **Risks / study notes:** Prevents dropping legacy SquashFS identification.

### `squashfs4.img.xz`
- **Purpose:** SquashFS v4 detection fixture.
- **Important symbols/config:** `ID_FS_TYPE=squashfs`, usage `filesystem`, version `4.0`.
- **Dependencies:** Modern SquashFS probe path.
- **Integration role:** Subtest `squashfs4`.
- **Risks / study notes:** Complements `squashfs3` to ensure version-aware behavior.

### `swap-luks.img.xz`
- **Purpose:** Swap signature fixture associated with encrypted swap context.
- **Important symbols/config:** `ID_FS_TYPE=swap`, `ID_FS_USAGE=other`, swap v1 fields present.
- **Dependencies:** Swap probe path.
- **Integration role:** Subtest `swap-luks`.
- **Risks / study notes:** Name suggests crypto layering, but expected output is swap usage; avoid over-assuming container stack.

### `swap0.img.xz`
- **Purpose:** Legacy swap v0 detection fixture.
- **Important symbols/config:** `ID_FS_TYPE=swap`, usage `other`, version `0`.
- **Dependencies:** Swap parser legacy branch.
- **Integration role:** Subtest `swap0`; also used by `ts/blkid/usages` for `--usages other`.
- **Risks / study notes:** Important for `other/noother` filtering tests.

### `swap1-big.img.xz`
- **Purpose:** Swap v1 big-endian fixture.
- **Important symbols/config:** `ID_FS_TYPE=swap`, usage `other`, `ID_FS_ENDIANNESS=BIG`, block size `8192`.
- **Dependencies:** Endianness-aware swap parsing.
- **Integration role:** Subtest `swap1-big`.
- **Risks / study notes:** Endian coverage prevents silent metadata corruption in output fields.

### `swap1.img.xz`
- **Purpose:** Standard swap v1 fixture with label/UUID.
- **Important symbols/config:** `ID_FS_TYPE=swap`, usage `other`, label `SWAP-TEST`, UUID present.
- **Dependencies:** Swap v1 parser.
- **Integration role:** Subtest `swap1`.
- **Risks / study notes:** Baseline swap-v1 behavior; complements `swap0` and `swap1-big`.



