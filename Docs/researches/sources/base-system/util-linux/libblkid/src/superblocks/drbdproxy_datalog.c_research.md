# Research: sources/base-system/util-linux/libblkid/src/superblocks/drbdproxy_datalog.c

Source group: `group-009246-44c8bfc85a5e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `adaptec_raid.c`
- **Purpose:** Detect Adaptec/DPT RAID member metadata at last 512-byte sector.
- **Key symbols/config:** `struct adaptec_metadata`, `AD_SIGNATURE` (`"DPTM"`), `AD_MAGIC`; `probe_adraid()` checks `smagic`, `b0idcode`, sets `VERSION` from `resver`.
- **Dependencies:** `superblocks.h` probe APIs (`blkid_probe_get_buffer`, `blkid_probe_set_magic`, UUID/version setters).
- **Integration role:** Registers `adraid_idinfo` (`BLKID_USAGE_RAID`, `BLKID_NONE_MAGIC`) for offset-based probing in core loop.
- **Risks/study notes:** Hard-coded end-of-disk layout and packed struct assumptions; endian check uses big-endian constants, worth validating against real metadata samples.

### `apfs.c`
- **Purpose:** Identify APFS container superblock (`NXSB`) and validate integrity before reporting.
- **Key symbols/config:** `apfs_super_block`, `APFS_STANDARD_BLOCK_SIZE` (4096), `apfs_fletcher64()`, `apfs_verify_checksum()`, strict `type/subtype/pad/block_size` checks.
- **Dependencies:** `superblocks.h`, endian helpers, `blkid_probe_verify_csum`.
- **Integration role:** `apfs_idinfo` as filesystem prober with magic at `sboff=32`; sets UUID and block sizes.
- **Risks/study notes:** “Draconian” block-size check reduces false positives but may reject valid future variants.

### `bcache.c`
- **Purpose:** Probe both legacy `bcache` and `bcachefs` superblocks, including variable fields and multiple checksum algorithms.
- **Key symbols/config:** `bcache_super_block`, `bcachefs_super_block`, `BCACHE_SB_MAGIC`, `BCACHEFS_SB_MAGIC`; `bcache_verify_checksum()`, `bcachefs_validate_checksum()`, field-walking (`probe_bcachefs_sb_fields`).
- **Dependencies:** `crc32c`, `crc64`, `xxhash`, `buffer.h`, `superblocks.h`.
- **Integration role:** Exposes `bcache_idinfo` (`USAGE_OTHER`) and `bcachefs_idinfo` (`USAGE_FILESYSTEM`) with multiple candidate offsets/magics.
- **Risks/study notes:** Complex variable-length parsing; defensive range checks are critical. Unknown checksum types are accepted (soft-fail), which favors compatibility over strictness.

### `befs.c`
- **Purpose:** Detect BeFS (Haiku/BeOS) and extract label/version/volume ID via inode + B+tree traversal.
- **Key symbols/config:** Endian-flex macros `FS{16,32,64}_TO_CPU`; block-run navigation (`get_block_run`, `get_tree_node`); key lookup (`get_key_value`); UUID recovery via `be:volume_id`.
- **Dependencies:** `superblocks.h`, libc string/int helpers.
- **Integration role:** `befs_idinfo` supports both endian signatures and alternate offsets; sets FS endianness and block size.
- **Risks/study notes:** Deep metadata traversal has many corruption checks; still complex and easy to regress without crafted filesystem images.

### `bfs.c`
- **Purpose:** Minimal BFS filesystem signature detection.
- **Key symbols/config:** `bfs_idinfo` only; fixed 4-byte magic.
- **Dependencies:** `superblocks.h`.
- **Integration role:** Lightweight filesystem identification without custom probefunc.
- **Risks/study notes:** No structural validation, so depends on low collision probability of magic.

### `bitlocker.c`
- **Purpose:** Detect BitLocker volumes (Vista/Win7/ToGo), parse FVE metadata for version, UUID, optional description label.
- **Key symbols/config:** Header structs for Win7/ToGo and FVE metadata entries; `get_bitlocker_headers()`, `blkid_probe_is_bitlocker()`.
- **Dependencies:** `superblocks.h`, UTF-16 label conversion path, endian helpers.
- **Integration role:** Crypto prober (`bitlocker_idinfo`), plus helper used by NTFS/vFAT collision avoidance.
- **Risks/study notes:** Metadata walk uses entry-size increments and bounds checks; malformed metadata can return errors early.

### `bluestore.c`
- **Purpose:** Detect Ceph BlueStore backing block devices.
- **Key symbols/config:** `bluestore_phdr` and fixed magic `"bluestore block device"`.
- **Dependencies:** `superblocks.h`.
- **Integration role:** `bluestore_idinfo` (`USAGE_OTHER`) with trivial probefunc.
- **Risks/study notes:** No extra validation beyond magic; fast but collision resistance relies on unique signature.

### `btrfs.c`
- **Purpose:** Probe Btrfs superblock, including zoned devices and multiple checksum schemes.
- **Key symbols/config:** `btrfs_super_block`, checksum enum (`CRC32C/XXHASH/SHA256`), zoned helpers (`sb_log_offset`, `sb_write_pointer`), `btrfs_verify_csum()`.
- **Dependencies:** `crc32c`, `sha256`, `xxhash`, optional `<linux/blkzoned.h>`.
- **Integration role:** `btrfs_idinfo` supports standard and zoned magics; sets UUID/UUID_SUB, label, size/block metadata.
- **Risks/study notes:** Zoned path is conditional compile-time; unknown csum types are tolerated (skip validation), which may accept damaged/unsupported formats.

### `cramfs.c`
- **Purpose:** Detect cramfs (both endian variants), validate v2 CRC when enabled.
- **Key symbols/config:** `cramfs_super`, `CRAMFS_FLAG_FSID_VERSION_2`, `cramfs_verify_csum()`.
- **Dependencies:** `superblocks.h`, `crc32.h`.
- **Integration role:** Filesystem prober with endian hint-based parsing and version reporting.
- **Risks/study notes:** CRC check only for v2 flag; v1 relies mostly on magic and basic sanity.

### `cs_fvault2.c`
- **Purpose:** Detect Apple CoreStorage FileVault2 physical volume header.
- **Key symbols/config:** `cs_fvault2_sb`, `CS_MAGIC`, `cs_fvault2_verify_csum()`, strict checks (`version=1`, `checksum_algo=1`, `block_type=0x10`, `cipher=AES-XTS`).
- **Dependencies:** `superblocks.h`, `crc32c.h`.
- **Integration role:** Crypto prober `cs_fvault2_idinfo`; emits version and physical-volume UUID.
- **Risks/study notes:** Only one checksum algorithm/type supported; conservative detection may miss format variants.

### `ddf_raid.c`
- **Purpose:** Detect SNIA DDF RAID metadata near disk end, verify checksum and primary-header reference.
- **Key symbols/config:** `ddf_header`, `DDF_MAGIC`, `ddf_verify_csum()`, probes at `-1` and `-257` sectors.
- **Dependencies:** `crc32.h`, `superblocks.h`.
- **Integration role:** `ddfraid_idinfo` (`BLKID_NONE_MAGIC`) for RAID member identification.
- **Risks/study notes:** Uses fixed candidate offsets; nonstandard placements may be missed.

### `drbd.c`
- **Purpose:** Detect DRBD metadata v08/v09, validate bitmap granularity and zero padding.
- **Key symbols/config:** `md_on_disk_08`, `meta_data_on_disk_9`, `BM_BLOCK_SIZE`, magics for clean/unclean variants.
- **Dependencies:** `superblocks.h`, unaligned member helpers/macros from internal headers.
- **Integration role:** RAID prober (`drbd_idinfo`) with hint-driven branch per metadata version.
- **Risks/study notes:** Strong padding checks reduce false positives but may reject unconventional yet readable metadata.

### `drbdmanage.c`
- **Purpose:** Detect DRBDmanage control volume and parse UUID/version.
- **Key symbols/config:** ASCII header `"$DRBDmgr=q"`, hex UUID + newline validation; optional persistence magic at `0x1000`.
- **Dependencies:** `superblocks.h`, `bitops.h`, ctype checks.
- **Integration role:** `drbdmanage_idinfo` (`USAGE_OTHER`) for control-plane volume discovery.
- **Risks/study notes:** Version reads via `be32_to_cpu` on field named `version_le` (worth verifying format docs vs implementation).

### `drbdproxy_datalog.c`
- **Purpose:** Identify DRBD Proxy datalog volumes and expose UUID/version.
- **Key symbols/config:** `log_header_t`, magic `"DRBDdlh*"`.
- **Dependencies:** `superblocks.h`.
- **Integration role:** `drbdproxy_datalog_idinfo` filesystem-usage prober.
- **Risks/study notes:** Very shallow validation (mainly magic + parse fields).

### `erofs.c`
- **Purpose:** Detect EROFS and optionally verify superblock checksum.
- **Key symbols/config:** `erofs_super_block`, `EROFS_FEATURE_SB_CSUM`, `erofs_verify_checksum()` with block-size-derived checksum range.
- **Dependencies:** `superblocks.h`, `crc32c.h`.
- **Integration role:** Filesystem prober with UUID/label/size/blocksize reporting.
- **Risks/study notes:** Requires careful `blkszbits` bounds to avoid underflow/overflow; code includes these guards.

### `exfat.c`
- **Purpose:** Robust exFAT detection, boot-region checksum verification, label extraction from root directory entries.
- **Key symbols/config:** `exfat_super_block`, FAT chain traversal (`next_cluster`), `find_label()`, `exfat_boot_checksum()`, `exfat_valid_superblock()`.
- **Dependencies:** `superblocks.h`; interacts with `vfat_idinfo` via `blkid_probe_is_exfat()`.
- **Integration role:** Filesystem prober and collision-avoidance helper for partition parsing.
- **Risks/study notes:** Many sanity checks reduce false positives; FAT walk bounded by `EXFAT_MAX_DIR_SIZE`, good for corruption resistance.

### `exfs.c`
- **Purpose:** Probe XFS-like `exfs` superblock (big-endian on disk) with extensive sanity checks.
- **Key symbols/config:** `exfs_super_block`, `sb_from_disk()`, `exfs_verify_sb()` constraints on block/inode/AG/realtime geometry.
- **Dependencies:** `superblocks.h`, endian helpers.
- **Integration role:** Filesystem prober setting label/UUID and block sizes.
- **Risks/study notes:** Good anti-false-positive logic; check list is dense and regression-prone if format evolves.

### `ext.c`
- **Purpose:** Unified probing for `ext2/ext3/ext4/ext4dev` and `jbd`.
- **Key symbols/config:** `ext2_super_block`, `ext_get_super()` (with metadata checksum logic), feature-bit compatibility matrices, `ext_get_info()`.
- **Dependencies:** `superblocks.h`, `crc32c.h`, optional `O_DIRECT` re-read path.
- **Integration role:** Multiple idinfos sharing same magic; distinguishes types by feature flags and test-filesystem bit.
- **Risks/study notes:** Subtle type discrimination rules; one notable issue is `fssize` uses only low 32-bit block count even when 64-bit flag exists.

### `f2fs.c`
- **Purpose:** Detect F2FS, validate optional superblock checksum, emit label/uuid/version/sizes.
- **Key symbols/config:** `f2fs_super_block`, dual known SB offsets constants, `f2fs_validate_checksum()`.
- **Dependencies:** `superblocks.h`, `crc32.h`.
- **Integration role:** Filesystem prober (`f2fs_idinfo`) using primary SB magic.
- **Risks/study notes:** Version 1.0 bypasses checksum/structure assumptions; blocksize shift guarded to avoid overflow.

### `gfs.c`
- **Purpose:** Detect GFS1/GFS2 by shared magic plus format-range checks.
- **Key symbols/config:** `gfs2_sb`, `GFS_FORMAT_FS`, `GFS_FORMAT_MULTI`, `gfs2_format_is_valid()`.
- **Dependencies:** `superblocks.h`.
- **Integration role:** Two idinfos (`gfs`, `gfs2`) at same offset; type resolved by format values.
- **Risks/study notes:** GFS1 path sets minimal metadata; GFS2 adds version/blocksize.

### `hfs.c`
- **Purpose:** Probe HFS and HFS+ (including embedded HFS+ in HFS wrapper), derive UUID, extract label.
- **Key symbols/config:** MDB and HFS+ volume/header structs; `hfs_set_uuid()` (MD5-based), catalog traversal in `probe_hfsplus()`.
- **Dependencies:** `superblocks.h`, `md5.h`, endian helpers.
- **Integration role:** Separate tolerant probers for `hfs` and `hfsplus`.
- **Risks/study notes:** HFS+ label extraction relies on B-tree assumptions; many bounds checks but still complex parsing path.

### `highpoint_raid.c`
- **Purpose:** Detect HighPoint RAID members (45x end-of-disk metadata; 37x magic at fixed offset).
- **Key symbols/config:** `HPT45X_MAGIC_OK/BAD`, `probe_highpoint45x()`, `probe_highpoint37x()`.
- **Dependencies:** `superblocks.h`.
- **Integration role:** Two RAID idinfos with differing strategies (`BLKID_NONE_MAGIC` vs magic table).
- **Risks/study notes:** 37x probefunc only checks whole-disk/regular-file precondition; relies mostly on magic match.

### `hpfs.c`
- **Purpose:** Validate HPFS via super + spare-super blocks, then read boot block for label/serial/version.
- **Key symbols/config:** `hpfs_super_block`, `hpfs_spare_super`, `hpfs_boot_block`; fixed offsets `0x2000`, `0x2200`.
- **Dependencies:** `superblocks.h`.
- **Integration role:** Filesystem prober sets blocksize 512 and optional UUID/label.
- **Risks/study notes:** Multi-structure verification improves confidence; assumes classic on-disk layout.

### `iso9660.c`
- **Purpose:** Probe ISO9660/High Sierra/Joliet, extract rich identifiers, derive UUID from timestamp, validate root directory record.
- **Key symbols/config:** descriptor structs, `probe_iso9660_set_uuid()`, `merge_utf16be_ascii()`, session offset hint support.
- **Dependencies:** `superblocks.h`, `iso9660.h`, charset helpers.
- **Integration role:** Tolerant filesystem prober with many `ID_*` tags and version strings.
- **Risks/study notes:** Parsing logic is extensive; root-dir self-entry validation is key false-positive mitigation.

### `isw_raid.c`
- **Purpose:** Detect Intel Matrix/ISW RAID metadata near disk end.
- **Key symbols/config:** `isw_metadata`, signature `"Intel Raid ISM Cfg Sig. "`, sector-size-aware offset.
- **Dependencies:** `superblocks.h`.
- **Integration role:** RAID prober `iswraid_idinfo` (`BLKID_NONE_MAGIC`).
- **Risks/study notes:** Minimal integrity checks (signature/version string only).

### `jfs.c`
- **Purpose:** Detect JFS and validate internal block-size/log2 relationships.
- **Key symbols/config:** `jfs_super_block`; checks `js_bsize/js_l2bsize`, `js_pbsize/js_l2pbsize`, `js_l2bfactor`.
- **Dependencies:** `superblocks.h`.
- **Integration role:** Filesystem prober sets UUID/label/fs block size.
- **Risks/study notes:** Good consistency checks; no checksum verification.

### `jmicron_raid.c`
- **Purpose:** Probe JMicron RAID metadata at final sector with checksum and mode checks.
- **Key symbols/config:** `jm_metadata`, `JM_SIGNATURE`, `jm_checksum()` (16-bit additive property), mode range `<=5`.
- **Dependencies:** `superblocks.h`.
- **Integration role:** RAID idinfo (`jmicron_raid_member`) with version extraction.
- **Risks/study notes:** Checksum acceptance (`sum == 0 || 1`) is format-specific and should be regression-tested with real samples.

### `linux_raid.c`
- **Purpose:** Detect Linux MD RAID superblocks v0.90 and v1.x at multiple canonical offsets.
- **Key symbols/config:** `mdp0_super_block`, `mdp1_super_block`, `probe_raid0()`, `probe_raid1()`, `raid1_verify_csum()`.
- **Dependencies:** `superblocks.h`.
- **Integration role:** Single RAID prober `linuxraid_idinfo` with internal multi-version dispatch and version tagging (`1.0/1.1/1.2`).
- **Risks/study notes:** Includes partition-table collision logic and endianness handling for v0; complex but central to mdadm detection reliability.

### `lsi_raid.c`
- **Purpose:** Detect LSI MegaRAID member signature in last sector.
- **Key symbols/config:** `LSI_SIGNATURE` (`"$XIDE$"`).
- **Dependencies:** `superblocks.h`.
- **Integration role:** Simple RAID prober (`lsi_mega_raid_member`).
- **Risks/study notes:** Signature-only validation.

### `luks.c`
- **Purpose:** Detect LUKS1/LUKS2 headers; fallback-scan known secondary LUKS2 offsets; special OPAL-locked path.
- **Key symbols/config:** `luks_phdr`, `luks2_phdr`, `LUKS_MAGIC`, `LUKS_MAGIC_2`, `secondary_offsets[]`, `luks_valid()`, `luks_attributes()`.
- **Dependencies:** `superblocks.h`, OPAL helper `blkdid_probe_is_opal_locked`.
- **Integration role:** Two idinfos: generic `luks_idinfo` and early-run `luks_opal_idinfo`.
- **Risks/study notes:** Secondary-header scan skipped in safeprobe mode; good for safety but may miss damaged-primary recoverable headers in that mode.

### `lvm.c`
- **Purpose:** Probe LVM1/LVM2 PV labels and also DM-related formats (`snapshot`, `verity`, `integrity`).
- **Key symbols/config:** `lvm2_pv_label_header`, `lvm2_calc_crc()`, UUID formatter; `probe_verity()`, `probe_integrity()`.
- **Dependencies:** `superblocks.h`.
- **Integration role:** Multiple idinfos (`LVM2_member`, `LVM1_member`, `DM_*`) and wiper hints for LVM collisions.
- **Risks/study notes:** LVM2 parser handles label at 0k/1k and verifies sector index + CRC, which is strong; version for integrity is minimal check.

### `minix.c`
- **Purpose:** Detect Minix v1/v2/v3 superblocks with endian handling and sanity checks.
- **Key symbols/config:** `get_minix_version()`, swab helpers, inode/zone map consistency checks, ext-magic collision check.
- **Dependencies:** `superblocks.h`, `minix.h`.
- **Integration role:** Filesystem prober with multiple LE/BE magics and version reporting.
- **Risks/study notes:** Explicit anti-collision check with ext magic is important due historical false positives.

### `mpool.c`
- **Purpose:** Detect Micron `mpool` superblock and verify CRC32C.
- **Key symbols/config:** `omf_sb_descriptor`, magic `"mpoolDev"`, CRC over struct prefix.
- **Dependencies:** `crc32c.h`, `superblocks.h`.
- **Integration role:** Filesystem prober setting pool UUID and name.
- **Risks/study notes:** Tight struct+CRC check makes false positives unlikely.

### `netware.c`
- **Purpose:** Detect NetWare NSS pool metadata and report pool UUID/version.
- **Key symbols/config:** `netware_super_block`, magic `"SPB5"` at 4KB.
- **Dependencies:** `superblocks.h`.
- **Integration role:** Filesystem prober named `nss`.
- **Risks/study notes:** Minimal validation beyond magic + field reads.

### `nilfs.c`
- **Purpose:** Probe NILFS2 using primary and backup superblocks, validate CRC and choose newer checkpoint.
- **Key symbols/config:** `nilfs_super_block`, `NILFS_SB_OFFSET`, `NILFS_SBB_OFFSET`, `nilfs_valid_sb()`.
- **Dependencies:** `superblocks.h`, `crc32.h`.
- **Integration role:** `nilfs2_idinfo` with no static magic table (`BLKID_NONE_MAGIC`), fully probefunc-driven.
- **Risks/study notes:** Good dual-superblock resilience; comparison logic around `s_last_cno` should be revisited if spec semantics differ.

### `ntfs.c`
- **Purpose:** Validate NTFS BPB geometry, MFT locations, and parse volume label from `$Volume` MFT record.
- **Key symbols/config:** `ntfs_super_block`, `__probe_ntfs()`, MFT attribute walk for `MFT_RECORD_ATTR_VOLUME_NAME`.
- **Dependencies:** `superblocks.h`; helper `blkid_probe_is_ntfs()`.
- **Integration role:** Filesystem prober and collision helper for other modules.
- **Risks/study notes:** Strong anti-false-positive strategy (BPB + FILE records + cluster bounds); attribute parsing guarded by bounds checks.

### `nvidia_raid.c`
- **Purpose:** Detect NVIDIA MediaShield RAID metadata near disk end with checksum validation.
- **Key symbols/config:** `nv_metadata`, `NVIDIA_SIGNATURE`, `nvraid_verify_checksum()`.
- **Dependencies:** `superblocks.h`.
- **Integration role:** RAID prober with version reporting.
- **Risks/study notes:** Requires exact expected metadata size and word count.

### `ocfs.c`
- **Purpose:** Probe OCFS1/NTOCFS, OCFS2, and Oracle ASM signatures.
- **Key symbols/config:** OCFS headers and macros for packed version/length fields; `probe_ocfs()`, `probe_ocfs2()`, `probe_oracleasm()`.
- **Dependencies:** `superblocks.h`.
- **Integration role:** Three separate idinfos with different offsets/magics; sets `SEC_TYPE` for OCFS variants.
- **Risks/study notes:** OCFS1 path copies packed structs from raw buffers (safe for alignment), but validation depth is moderate.

### `promise_raid.c`
- **Purpose:** Detect Promise FastTrak RAID metadata by scanning known sector offsets from disk end.
- **Key symbols/config:** `PDC_SIGNATURE`, sector candidate list in `probe_pdcraid()`.
- **Dependencies:** `superblocks.h`.
- **Integration role:** RAID prober (`BLKID_NONE_MAGIC`) for vendor-specific layouts.
- **Risks/study notes:** Early return on `nsectors < sectors[i]` inside loop can stop scanning subsequent candidates; worth reviewing intent/order.

### `refs.c`
- **Purpose:** Minimal ReFS signature matcher.
- **Key symbols/config:** `refs_idinfo` with fixed 8-byte magic.
- **Dependencies:** `superblocks.h`.
- **Integration role:** Filesystem identification without extra probing.
- **Risks/study notes:** Signature-only detection.

### `reiserfs.c`
- **Purpose:** Probe ReiserFS v3.x and Reiser4, including version differentiation and basic block checks.
- **Key symbols/config:** `reiserfs_super_block`, `reiser4_super_block`, magic variants (`ReIsErFs/ReIsEr2Fs/ReIsEr3Fs/ReIsEr4`).
- **Dependencies:** `superblocks.h`.
- **Integration role:** Two filesystem idinfos with custom probefuncs; sets label/uuid/version/block sizes.
- **Risks/study notes:** ReiserFS check for superblock-in-journal avoids wrong-offset hits.

### `romfs.c`
- **Purpose:** Detect ROMFS and verify checksum over first up-to-512 bytes.
- **Key symbols/config:** `romfs_super_block`, `romfs_verify_csum()` sum-to-zero check.
- **Dependencies:** `superblocks.h`.
- **Integration role:** Filesystem prober; sets label and fixed 1KB block semantics.
- **Risks/study notes:** Simple checksum model; assumes classic ROMFS header format.

### `scoutfs.c`
- **Purpose:** Detect ScoutFS data/meta devices and verify 4KB superblock CRC.
- **Key symbols/config:** `scoutfs_super_block`, `SCOUTFS_FLAG_IS_META_BDEV`, dual idinfos with `hint` (`SCOUTFS_TYPE_DATA/METADATA`).
- **Dependencies:** `superblocks.h`, `crc32c.h`.
- **Integration role:** Two filesystem types (`scoutfs_meta`, `scoutfs_data`) sharing parser, differentiated by flag + hint.
- **Risks/study notes:** Good collision control via CRC + flag consistency; sets wiper region.

### `silicon_raid.c`
- **Purpose:** Detect Silicon Image Medley RAID metadata at disk end.
- **Key symbols/config:** Large `silicon_metadata`, `SILICON_MAGIC`, checksum over prefix (`silraid_checksum()`).
- **Dependencies:** `superblocks.h`.
- **Integration role:** RAID prober with version from `major/minor_ver`.
- **Risks/study notes:** Packed offset-based struct is brittle to vendor format revisions.

### `squashfs.c`
- **Purpose:** Probe SquashFS v4+ and legacy SquashFS3 (LE/BE).
- **Key symbols/config:** `sqsh_super_block`, `probe_squashfs()` (ver >=4), `probe_squashfs3()` with endian-disambiguation by magic.
- **Dependencies:** `superblocks.h`, `bitops.h`.
- **Integration role:** Two filesystem idinfos (`squashfs`, `squashfs3`) to preserve legacy identification.
- **Risks/study notes:** SquashFS3 path sets fixed 1KB block size rather than on-disk value.

### `stratis.c`
- **Purpose:** Detect Stratis blockdev metadata from two possible SB copies with CRC verification.
- **Key symbols/config:** `stratis_sb`, `STRATIS_MAGIC`, `stratis_valid_sb()`, UUID formatting with inserted hyphens.
- **Dependencies:** `superblocks.h`, `crc32c.h`.
- **Integration role:** RAID-usage prober exposing dev UUID, pool UUID, sectors, init time.
- **Risks/study notes:** Robust dual-copy fallback; only first 16-sector metadata area inspected.

### `superblocks.c`
- **Purpose:** Core superblock probing framework: registry, probing loop, safeprobe ambiguity handling, tag setters.
- **Key symbols/config:** `idinfos[]` ordering, `superblocks_probe()`, `superblocks_safeprobe()`, filter APIs, setters (`blkid_probe_set_*`).
- **Dependencies:** `superblocks.h` plus internal blkid chain/filter infrastructure.
- **Integration role:** Central orchestrator that all per-format probers plug into; determines detection precedence and conflict behavior.
- **Risks/study notes:** `idinfos[]` order is behavior-critical (e.g., OPAL first, RAID before FS); changing order can cause detection regressions.

### `superblocks.h`
- **Purpose:** Shared declarations for all superblock probers and helper APIs.
- **Key symbols/config:** `enum blkid_endianness`, extern `*_idinfo` declarations, setter function prototypes, helper `blkid32_to_cpu()`.
- **Dependencies:** `blkidP.h`.
- **Integration role:** Contract layer connecting individual prober modules with core framework.
- **Risks/study notes:** Must stay synchronized with implementation list; missing extern/prototype causes linkage/build issues.

### `swap.c`
- **Purpose:** Detect swap v0/v1 and suspend signatures (swsuspend, TuxOnIce, etc.), extract UUID/label/size where applicable.
- **Key symbols/config:** `swap_header_v1_2`, multiple magic offsets for page sizes, `swap_set_info_swap1()`, `probe_swsuspend()`.
- **Dependencies:** `superblocks.h`.
- **Integration role:** Two idinfos (`swap`, `swsuspend`) under `USAGE_OTHER`; also avoids misclassifying TuxOnIce as plain swap.
- **Risks/study notes:** Uses signature-at-page-end heuristics; relies on predefined page-size candidates.

### `sysv.c`
- **Purpose:** Probe System V and Xenix filesystems with manual offset scans.
- **Key symbols/config:** `xenix_super_block`, `sysv_super_block`, `probe_sysv()` scans blocks `{0,9,15,18}` for magic.
- **Dependencies:** `superblocks.h`.
- **Integration role:** `xenix_idinfo` and `sysv_idinfo`; `sysv` uses `BLKID_NONE_MAGIC` and full probefunc detection.
- **Risks/study notes:** SysV path intentionally custom due endian/offset variability; label extraction is limited.

### `ubi.c`
- **Purpose:** Detect UBI erase-counter headers and validate header CRC.
- **Key symbols/config:** `ubi_ec_hdr`, `ubi_verify_csum()`, magic `"UBI#"`; reports version and `image_seq` as UUID string.
- **Dependencies:** `superblocks.h`, `crc32.h`.
- **Integration role:** RAID-usage prober (`ubi_idinfo`).
- **Risks/study notes:** Parses EC header only; does not inspect deeper UBI/UBIFS volume metadata.

