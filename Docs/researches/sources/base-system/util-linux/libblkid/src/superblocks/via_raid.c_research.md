# Research: sources/base-system/util-linux/libblkid/src/superblocks/via_raid.c

Source group: `group-009247-de55b24d7f3a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/util-linux/libblkid/src/superblocks/ubifs.c`
- **Purpose**: Detect UBIFS superblock, validate checksum, export UUID/version/size.
- **Important symbols/config**: `struct ubifs_ch`, `struct ubifs_sb_node`; magic `0x06101831` (`"\x31\x18\x10\x06"`); checksum over `sqnum..end` via `ul_crc32`.
- **Dependencies**: `superblocks.h` probe APIs, `crc32.h`, endian helpers (`le32_to_cpu`).
- **Integration role**: `ubifs_idinfo` registers `probe_ubifs` as filesystem detector.
- **Risks**: Structure packing and fixed superblock layout assumptions; corrupted `leb_size * leb_cnt` can misreport size if not otherwise sanity-checked.
- **Study notes**: Good example of “magic + checksum + metadata export” minimal probe pattern.

### FILE: `sources/base-system/util-linux/libblkid/src/superblocks/udf.c`
- **Purpose**: Robustly detect UDF among ECMA-167/ISO13346 volumes and extract rich identifiers/version.
- **Important symbols/config**: many on-disk descriptor structs; tag IDs (`PVD/LVD/LVID/...`), VSD scan at `0x8000`, candidate block sizes `{sector,512,1024,2048,4096}`, descriptor cap `count<=64`.
- **Dependencies**: `superblocks.h`; charset conversion (`ul_encode_to_utf8`), probe label/UUID APIs, endian conversion.
- **Integration role**: `udf_idinfo` uses tolerant generic magics (`BEA01`, `NSR02`, etc.) and defers true classification to deep parsing in `probe_udf`.
- **Risks**: Complex control flow and many descriptor variants; partial/invalid media can cause early exits; intentionally incomplete LVID chain traversal may underreport exact UDF revision.
- **Study notes**: This is a “disambiguation-heavy” probe: generic magic match first, semantic validation later.

### FILE: `sources/base-system/util-linux/libblkid/src/superblocks/ufs.c`
- **Purpose**: Detect UFS/UFS2 across multiple historical superblock offsets and endian variants.
- **Important symbols/config**: `struct ufs_super_block`; offsets `{0,8,64,256} * 1024`; magic set includes `UFS2_MAGIC`, `UFS_MAGIC`, feature variants.
- **Dependencies**: `superblocks.h`, endian helpers, `offsetof` for setting precise magic location.
- **Integration role**: `ufs_idinfo` uses `BLKID_NONE_MAGIC`; all matching logic is internal to `probe_ufs`.
- **Risks**: Large packed struct with OS-specific unions; potential false positives reduced but still reliant on magic + limited sanity checks.
- **Study notes**: Demonstrates when probe-time scanning is preferred over huge static `.magics` tables.

### FILE: `sources/base-system/util-linux/libblkid/src/superblocks/vdo.c`
- **Purpose**: Detect VDO metadata and expose VDO UUID.
- **Important symbols/config**: `struct vdo_super_block`; magic `"dmvdo001"` at start.
- **Dependencies**: `superblocks.h` only.
- **Integration role**: `vdo_idinfo` registered as `BLKID_USAGE_OTHER`.
- **Risks**: Very shallow validation (magic + UUID only), by design.
- **Study notes**: Minimal probe useful as template for metadata types with stable header signature.

### FILE: `sources/base-system/util-linux/libblkid/src/superblocks/vfat.c`
- **Purpose**: Validate FAT12/16/32, classify version, extract labels/serial/size/block geometry.
- **Important symbols/config**: BPB structs (`msdos_super_block`, `vfat_super_block`), root-dir label scan, FAT32 FSINFO signature checks, cluster thresholds (`FAT12_MAX/FAT16_MAX/FAT32_MAX`), magic set includes jump opcodes + boot sig.
- **Dependencies**: `superblocks.h`, `pt-mbr.h`, probe helpers (tiny-disk mode, BitLocker detection).
- **Integration role**: `vfat_idinfo` and exported helper `blkid_probe_is_vfat()` also used by DOS partition parser to avoid misclassification.
- **Risks**: FAT parsing edge cases on malformed media; deliberate compatibility allowances (zeroed FSINFO signatures) trade strictness for real-world tolerance.
- **Study notes**: Important anti-false-positive logic against pseudo-FAT headers (`JFS`/`HPFS`) and BitLocker.

### FILE: `sources/base-system/util-linux/libblkid/src/superblocks/via_raid.c`
- **Purpose**: Detect VIA RAID member metadata at disk end.
- **Important symbols/config**: `struct via_metadata`; signature `0xAA55`; version `<=2`; checksum over first 50 bytes.
- **Dependencies**: `superblocks.h`, whole-disk checks (`blkid_probe_is_wholedisk`).
- **Integration role**: `viaraid_idinfo` (`BLKID_USAGE_RAID`, `minsz=0x10000`, no static magics).
- **Risks**: End-of-device metadata assumptions; checksum is weak 8-bit sum.
- **Study notes**: Typical RAID-member probe pattern: location-based read + small integrity gate.

### FILE: `sources/base-system/util-linux/libblkid/src/superblocks/vmfs.c`
- **Purpose**: Detect VMware VMFS filesystem and VMFS volume member formats.
- **Important symbols/config**: separate headers `vmfs_fs_info` and `vmfs_volume_info`; fixed offsets (`kboff=2048` for FS, `kboff=1024` for volume), UUID formatting with byte reordering.
- **Dependencies**: `superblocks.h`, endian conversion for `ver`.
- **Integration role**: two registrations: `vmfs_fs_idinfo` (filesystem) and `vmfs_volume_idinfo` (RAID-like member).
- **Risks**: Limited structural validation beyond magic/field extraction; optional LVM UUID fetch at hardcoded offset may be absent.
- **Study notes**: Shows multi-personality probing from same format family via different idinfo entries.

### FILE: `sources/base-system/util-linux/libblkid/src/superblocks/vxfs.c`
- **Purpose**: Detect Veritas VxFS and report version/block size/endianness.
- **Important symbols/config**: `struct vxfs_super_block`; two magics with different `kboff` and `.hint` endianness.
- **Dependencies**: `superblocks.h`; `blkid32_to_cpu` using magic-provided endian hint.
- **Integration role**: `vxfs_idinfo` relies on magic table to seed endianness before probe.
- **Risks**: Sparse validation (primarily magic + interpreted fields).
- **Study notes**: Clean example of using `mag->hint` to decode mixed-endian on-disk formats.

### FILE: `sources/base-system/util-linux/libblkid/src/superblocks/xfs.c`
- **Purpose**: Detect XFS filesystem and external XFS log, with strong superblock validation and v5 CRC checks.
- **Important symbols/config**: large `xfs_super_block`; `xfs_verify_sb()` sanity matrix (sizes/log exponents/ranges), v5 requirements (`MOREBITSBIT`, `CRCBIT`) and CRC32C over sector excluding `sb_crc`; external log header magic `0xFEEDbabe`.
- **Dependencies**: `superblocks.h`, `crc32c.h`, endian helpers, `blkid_probe_get_sb_buffer`.
- **Integration role**: two idinfo entries: `xfs_idinfo` (filesystem magic `XFSB`) and `xfs_log_idinfo` (`BLKID_NONE_MAGIC`, scan first 256 KiB for log records).
- **Risks**: High complexity and many constraints; correctness depends on strict endian conversions and offset-excluded CRC implementation.
- **Study notes**: One of the most defensive probes in this set; good reference for anti-false-positive validation design.

### FILE: `sources/base-system/util-linux/libblkid/src/superblocks/zfs.c`
- **Purpose**: Detect ZFS member labels by parsing nvlist/nvpair structures from vdev label areas; extract pool/member IDs, label, version, ashift-derived block size.
- **Important symbols/config**: label geometry (`VDEV_LABEL_SIZE`, four labels, `VDEV_LABEL_NVPAIR` offset), min device size 64 MiB, nvpair type constants, state gating (`POOL_STATE_*`), alignment-safe `copy_be32_to_cpu`.
- **Dependencies**: `superblocks.h`, endian helpers, partition-cover check, debug macros.
- **Integration role**: `zfs_idinfo` as `zfs_member`, no static magic; validates by finding at least one structurally valid label.
- **Risks**: Manual parser over complex nested metadata; malformed nvlist can trigger many rejection paths; endianness handling is subtle.
- **Study notes**: Good case study in “no single magic” probing via bounded structured parse plus semantic checks.

### FILE: `sources/base-system/util-linux/libblkid/src/superblocks/zonefs.c`
- **Purpose**: Detect ZoneFS superblock, verify checksum, export label/UUID/fixed block size.
- **Important symbols/config**: magic `"SFOZ"` (`'Z''O''F''S'` LE), fixed 4096-byte superblock and block size, CRC excludes `s_crc` field.
- **Dependencies**: `superblocks.h`, `crc32.h`, `offsetof`.
- **Integration role**: `zonefs_idinfo` with explicit magic at offset 0.
- **Risks**: Assumes fixed on-disk layout and 4K block model; minimal feature validation beyond CRC.
- **Study notes**: Compact modern probe with explicit integrity check and deterministic geometry.

