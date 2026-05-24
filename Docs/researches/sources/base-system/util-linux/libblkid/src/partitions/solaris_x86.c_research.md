# Research: sources/base-system/util-linux/libblkid/src/partitions/solaris_x86.c

Source group: `group-009245-e601acf93c8a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/util-linux/libblkid/src/partitions/aix.c`
- **Purpose:** Minimal AIX partition-table detector for libblkid; recognizes AIX by a 4-byte disk-start magic and registers table type `"aix"`.
- **Important symbols/config:** `probe_aix_pt()`, `aix_pt_idinfo`, `BLKID_AIX_MAGIC_STRING`/`_STRLEN` (from `aix.h`), `BLKID_NONE/OK`.
- **Dependencies:** `partitions.h` APIs (`blkid_probe_get_partlist`, `blkid_partlist_new_parttable`, `blkid_partitions_need_typeonly`).
- **Integration role:** Participates in `idinfos[]` probing chain; intentionally conflicts with DOS heuristics are handled in DOS parser (DOS explicitly ignores AIX magic match).
- **Risks:** Detection is signature-only (no structural validation), so false positives are possible if first 4 bytes match by chance.
- **Study notes:** Design mirrors kernel/userspace policy split: this prober is strict about signature, while DOS path contains AIX-exclusion guard.

### FILE: `sources/base-system/util-linux/libblkid/src/partitions/aix.h`
- **Purpose:** Defines AIX magic constants.
- **Important symbols/config:** `BLKID_AIX_MAGIC_STRING` (`\xC9\xC2\xD4\xC1`), `BLKID_AIX_MAGIC_STRLEN`.
- **Dependencies:** Consumed by `aix.c` and `dos.c`.
- **Integration role:** Centralizes magic bytes to keep AIX detection and DOS exclusion consistent.
- **Risks:** Any magic update must be synchronized with all callers.
- **Study notes:** Small but important cross-file coupling point.

### FILE: `sources/base-system/util-linux/libblkid/src/partitions/atari.c`
- **Purpose:** Full Atari partition parser, including primary entries, XGM extended chains, and ICD variant handling.
- **Important symbols/config:** `atari_part_def`, `atari_rootsector`, `_linux_isalnum` table, `is_valid_dimension`, `parse_partition`, `parse_extended`, `probe_atari_pt`, IDs like `"XGM"`, common IDs `{GEM,BGM,LNX,SWP,RAW}`.
- **Dependencies:** `partitions.h`; endian helpers (`be32_to_cpu`), `blkid_probe_get_sector/buffer`, partlist/parttable APIs.
- **Integration role:** Adds `"atari"` table with per-partition type strings from 3-byte IDs; follows kernel-like alnum behavior for signature confidence.
- **Risks:**  
  - Hard-coded extended-chain loop cap (`ct > 100`) may truncate malformed-but-deep chains.  
  - Validity requires active flag + alnum ID + bounded dimensions; unusual but valid legacy layouts might be skipped.  
  - Assumes 512-byte sectors and disk size <= `INT32_MAX` sectors.
- **Study notes:** Not magic-driven (`BLKID_NONE_MAGIC`); detection is inferred from plausible on-disk structures and partition entry sanity.

### FILE: `sources/base-system/util-linux/libblkid/src/partitions/bsd.c`
- **Purpose:** BSD disklabel parser for FreeBSD/NetBSD/OpenBSD variants, including nested-in-MBR interpretation.
- **Important symbols/config:** `BLKID_MAG_SECTOR/OFFSET/LASTOFFSET`, `bsd_checksum()`, `probe_bsd_pt()`, `bsd_pt_idinfo` magic offsets (512, 64, 128), `BSD_MAXPARTITIONS`, `BSD_FS_UNUSED`.
- **Dependencies:** `pt-bsd.h`, `partitions.h`, parent MBR type constants (`MBR_FREEBSD_PARTITION`, etc.).
- **Integration role:** Can run standalone or as subtype probe from DOS; derives subtype name from parent partition type and sets offsets/types accordingly.
- **Risks:**  
  - Strict checksum validation can reject partially corrupted but readable labels.  
  - FreeBSD-relative-offset adjustment relies on heuristic (`partition[2].p_offset == 0`).  
  - Overflow/nesting checks skip out-of-parent entries.
- **Study notes:** Good example of nested PT semantics and parent-aware normalization.

### FILE: `sources/base-system/util-linux/libblkid/src/partitions/dasd.c`
- **Purpose:** DASD partition probing for s390-style CDL/LDL labels; extracts volume serial and partitions.
- **Important symbols/config:** `probe_dasd_pt()`, CDL/LDL detectors (`is_dasd_cdl_label`, `is_dasd_ldl_label`), F4 detection, `probe_dasd_pt_cdl`, `probe_dasd_pt_ldl`, `dasd_blocksizes[]={4096,2048,1024,512}`.
- **Dependencies:** `pt-dasd.h` structures/constants, `strutils.h` (`rtrim_whitespace`), `partitions.h`, endian helpers.
- **Integration role:** Registers `"dasd"` PT; sets `PTUUID`/table ID from converted EBCDIC volser; populates partition names/types from dataset names for CDL.
- **Risks:**  
  - Multi-blocksize probing increases robustness but also broadens false-positive surface.  
  - CDL geometry derivation depends on locating F4 label in a bounded scan window (blocks 3–20).  
  - Large-volume CCHH decoding is complex; off-by-one/geometry mismatch would misplace partitions.
- **Study notes:** Newer, more feature-rich parser compared with legacy ones; good target for focused tests on CDL vs LDL, block sizes, and large-volume encoding.

### FILE: `sources/base-system/util-linux/libblkid/src/partitions/dos.c`
- **Purpose:** Core MBR/DOS parser with primary, logical (EBR), and subtype sub-probing (BSD/UnixWare/Solaris/Minix).
- **Important symbols/config:** `probe_dos_pt`, `parse_dos_extended`, `is_extended`, `dos_nested[]`, guards for FAT/exFAT/NTFS/LVM-empty-MBR, AIX magic exclusion, `MBR_PT_OFFSET`, UUID generation from disk ID.
- **Dependencies:** `pt-mbr` accessors via `partitions.h`, superblock probes (`blkid_probe_is_vfat/exfat/ntfs`), `aix.h`.
- **Integration role:** High-priority general PT parser; creates `"dos"` table, assigns partition numbers, and launches nested subtype probes for selected primary entries.
- **Risks:**  
  - EBR parsing is defensive but heuristic-heavy (entry ordering assumptions, loop limits, duplicate checks).  
  - False positives mitigated by FS checks, but unusual boot sectors may still collide.  
  - Subprobe behavior depends on parent size/start correctness.
- **Study notes:** Central compatibility parser; many other probers depend on DOS nesting flow and parent metadata.

### FILE: `sources/base-system/util-linux/libblkid/src/partitions/gpt.c`
- **Purpose:** GPT parser with header/entry CRC validation, PMBR checks, fallback to backup header, plus standalone PMBR detector.
- **Important symbols/config:** `gpt_header`, `gpt_entry`, `get_gpt_header`, `is_pmbr_valid`, `probe_gpt_pt`, `probe_pmbr_pt`, `count_crc32`, GUID byte-order swap (`swap_efi_guid`).
- **Dependencies:** `crc32.h`, `partitions.h`, MBR helpers for PMBR, endian helpers.
- **Integration role:** Detects and exposes `"gpt"` PTUUID and per-partition UUID/type UUID/name/attributes; `pmbr_pt_idinfo` runs after GPT to represent protective-only MBR cases.
- **Risks:**  
  - Requires exact `sizeof_partition_entry == sizeof(struct gpt_entry)`; nonstandard GPT entry sizes are rejected.  
  - PMBR policy is conditional on flags (`BLKID_PARTS_FORCE_GPT`); behavior can differ by caller configuration.  
  - CRC or range failures lead to full rejection, even if some entries might be salvageable.
- **Study notes:** Strong integrity-first parser; useful reference for robust checksum/range validation patterns.

### FILE: `sources/base-system/util-linux/libblkid/src/partitions/mac.c`
- **Purpose:** Apple partition map parser (old Mac disklabel style).
- **Important symbols/config:** `mac_driver_desc`, `mac_partition`, `has_part_signature`, `probe_mac_pt`, signatures `0x504d`/`0x5453`, map_count cap at 256.
- **Dependencies:** `partitions.h`, block-size dependent reads (`get_mac_block`).
- **Integration role:** Registers `"mac"` table and exports partition name/type strings.
- **Risks:**  
  - Trusts driver descriptor block size; malformed values can prevent detection.  
  - Hard cap (`256`) may truncate pathological maps.  
  - Any invalid signature mid-map aborts probing.
- **Study notes:** Simple linear map walk; differs from DOS/GPT by native string-typed partition types.

### FILE: `sources/base-system/util-linux/libblkid/src/partitions/minix.c`
- **Purpose:** Minix nested partition parser (MBR-like layout distinguished by parent type).
- **Important symbols/config:** `probe_minix_pt`, `MINIX_MAXPARTITIONS`, parent-type gate `MBR_MINIX_PARTITION`.
- **Dependencies:** `partitions.h`, `minix.h`, MBR partition helpers.
- **Integration role:** Typically called as DOS subtype probe; emits `"minix"` table and reuses DOS-like partition fields.
- **Risks:**  
  - Requires correct parent context; standalone probing without parent intentionally fails.  
  - Only entries with Minix type are included; mixed tables partly ignored.
- **Study notes:** Clear example of “same on-disk format, differentiated by container type”.

### FILE: `sources/base-system/util-linux/libblkid/src/partitions/partitions.c`
- **Purpose:** Partition probing framework and binary API implementation for libblkid.
- **Important symbols/config:**  
  - Probe chain driver: `partitions_drv`, `idinfos[]` ordering.  
  - Core flow: `partitions_probe`, `idinfo_probe`, `blkid_partitions_do_subprobe`.  
  - Data models: `blkid_struct_partlist`, `blkid_struct_parttable`, `blkid_struct_partition`.  
  - API setters/getters for names, UUIDs, type strings/UUIDs, flags, and partition classification.
- **Dependencies:** internal libblkid core (`blkidP.h` via `partitions.h`), `sysfs.h`, `strutils.h`, `cctype.h`, list macros/utilities.
- **Integration role:** Orchestrates all PT probers, filter handling, non-binary tag emission (`PTTYPE`, `PTUUID`, `PART_ENTRY_*`), subprobe nesting, and partlist lifecycle.
- **Risks:**  
  - Correctness depends on probe ordering (`idinfos[]`), especially DOS/GPT/PMBR and subtype cases.  
  - Partlist reset-on-error behavior can drop partial findings by design.  
  - Partition-number semantics are synthetic and parser-dependent; consumers must not assume kernel-identical numbering for all exotic tables.
- **Study notes:** This is the control plane; understanding this file is prerequisite for debugging any individual PT parser behavior.

### FILE: `sources/base-system/util-linux/libblkid/src/partitions/partitions.h`
- **Purpose:** Internal partition-prober interface contract.
- **Important symbols/config:** declarations for partlist/table mutation APIs, PTUUID helpers, nested-dimension checks, per-prober `blkid_idinfo` externs.
- **Dependencies:** `blkidP.h`, `pt-mbr.h`.
- **Integration role:** Shared header wiring all PT modules to common infrastructure.
- **Risks:** Interface drift risk if implementations/signatures diverge.
- **Study notes:** Good index of extension points when adding a new partition parser.

### FILE: `sources/base-system/util-linux/libblkid/src/partitions/sgi.c`
- **Purpose:** SGI disklabel parser with checksum verification.
- **Important symbols/config:** `probe_sgi_pt`, `sgi_pt_checksum`, `SGI_MAXPARTITIONS`, magic `\x0B\xE5\xA9\x41`.
- **Dependencies:** `pt-sgi.h`, `partitions.h`.
- **Integration role:** Registers `"sgi"` table and emits numeric partition types.
- **Risks:** Corrupted checksum causes full rejection; no partial recovery path.
- **Study notes:** Straightforward fixed-layout parser with strong integrity gate.

### FILE: `sources/base-system/util-linux/libblkid/src/partitions/solaris_x86.c`
- **Purpose:** Solaris x86 VTOC slice parser (nested inside DOS partition).
- **Important symbols/config:** `solaris_vtoc`, `solaris_slice`, `probe_solaris_pt`, constants `SOLARIS_SECTOR`, `SOLARIS_MAGICOFFSET`, `SOLARIS_TAG_WHOLEDISK`.
- **Dependencies:** `partitions.h`; parent partition via partlist context.
- **Integration role:** Usually invoked as DOS subtype; creates `"solaris"` table at offset sector 1 and maps slices to partitions (excluding whole-disk tag).
- **Risks:**  
  - Version gate (`v_version == 1`) rejects others.  
  - Nested-dimension validation may drop malformed or nonstandard slice coordinates.
- **Study notes:** Uses parent-relative offsets; good comparison point against BSD handling.

### FILE: `sources/base-system/util-linux/libblkid/src/partitions/sun.c`
- **Purpose:** Sun/Solaris-SPARC disklabel parser with checksum and optional VTOC metadata use.
- **Important symbols/config:** `probe_sun_pt`, `sun_pt_checksum`, `SUN_VTOC_SANITY`, `SUN_VTOC_VERSION`, `SUN_TAG_WHOLEDISK`, cylinder-based offset conversion (`spc = nhead*nsect`).
- **Dependencies:** `pt-sun.h`, `partitions.h`.
- **Integration role:** Registers `"sun"` PT and emits partitions with optional type/flags from VTOC infos.
- **Risks:**  
  - Geometry-derived start conversion depends on consistent header fields.  
  - Fallback logic (`use_vtoc`) is permissive for old labels; may accept ambiguous metadata.
- **Study notes:** Highlights historical compatibility compromises in legacy label parsing.

### FILE: `sources/base-system/util-linux/libblkid/src/partitions/ultrix.c`
- **Purpose:** Ultrix disklabel parser from fixed late-sector location.
- **Important symbols/config:** `ULTRIX_SECTOR`, `ULTRIX_OFFSET`, `ULTRIX_MAGIC`, `probe_ultrix_pt`.
- **Dependencies:** `partitions.h`; direct sector read + in-sector struct offset.
- **Integration role:** Registers `"ultrix"` PT, sets magic explicitly, exports up to 8 partitions.
- **Risks:**  
  - Endianness assumptions are implicit (`pt_magic` compared directly).  
  - Fixed-location strategy is brittle for nonstandard images/layouts.
- **Study notes:** Minimal parser, mostly useful for niche legacy media detection.

### FILE: `sources/base-system/util-linux/libblkid/src/partitions/unixware.c`
- **Purpose:** UnixWare VTOC parser, generally nested within DOS partition.
- **Important symbols/config:** disklabel at sector 29; `UNIXWARE_VTOCMAGIC`; slice filters (`UNIXWARE_TAG_UNUSED`, `UNIXWARE_TAG_ENTIRE_DISK`, `UNIXWARE_FLAG_VALID`); `probe_unixware_pt`.
- **Dependencies:** `partitions.h`; parent partition context for nested-bound checks.
- **Integration role:** Exposed as `"unixware"` and commonly reached via DOS subtype probing.
- **Risks:**  
  - Relies on fixed location and version assumptions.  
  - Invalid parent/nesting dimensions lead to partition drops.
- **Study notes:** Another nested-label parser where parent bounds are critical for safe interpretation.

