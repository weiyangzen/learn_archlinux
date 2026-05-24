# Research: sources/base-system/lvm2/lib/device/dev-ext-udev-constants.h

Source group: `group-003803-8bfa00da7ce8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/lvm2/lib/device/bcache-utils.c](/home/sansha/Github/learn_archlinux/sources/base-system/lvm2/lib/device/bcache-utils.c)
- Purpose: Byte-range helpers built on block-based `bcache` API (prefetch/read/write/zero/set/invalidate).
- Important symbols/configuration: `byte_range_to_block_range`, `_update_bytes`, `struct updater`, callbacks (`partial_update_fn`, `whole_update_fn`), `GF_DIRTY`, `GF_ZERO`, `SECTOR_SHIFT`.
- Dependencies: `bcache_block_sectors`, `bcache_prefetch`, `bcache_get/put`, `bcache_invalidate`, libc `memcpy/memset`.
- Integration role: Convenience layer used by higher code that reasons in bytes, while cache core works in fixed sectors/blocks.
- Risks: Integer-boundary handling is partly guarded (`len + start` overflow check), but many callers may assume full success semantics; partial update path relies on read-modify-write and can fail mid-range.
- Study notes: `_update_bytes` is the core template; `write/zero/set` differ only in partial/whole callbacks.

### [sources/base-system/lvm2/lib/device/bcache.c](/home/sansha/Github/learn_archlinux/sources/base-system/lvm2/lib/device/bcache.c)
- Purpose: Core block cache with async/sync IO engines, writeback, prefetch, dirty tracking, invalidation, and fd-index indirection.
- Important symbols/configuration: `struct bcache`, `struct io_engine`, async `libaio` path (`io_setup/io_submit/io_getevents`), sync fallback, block flags (`BF_IO_PENDING`, `BF_DIRTY`), thresholds (`WRITEBACK_*`), globals `_fd_table` and `_last_byte_*`.
- Dependencies: `radix_tree`, `dm_list`, logging, signal handling (`sigint_caught`), libc, Linux IO/FS interfaces (`libaio`, `lseek/read/write`).
- Integration role: Shared low-level metadata/data read-write cache for device operations across LVM scanning/update flows.
- Risks: Global mutable state (`_fd_table`, `_last_byte_*`) suggests non-thread-safe behavior; nuanced partial-write clamping logic is duplicated in async/sync paths; error-list/dirty-list transitions are correctness-critical.
- Study notes: Follow lifecycle `bcache_create -> bcache_set_fd -> bcache_get/put/prefetch -> bcache_flush/invalidate -> destroy`; read `_lookup_or_read_block` and `_complete_io` first.

### [sources/base-system/lvm2/lib/device/bcache.h](/home/sansha/Github/learn_archlinux/sources/base-system/lvm2/lib/device/bcache.h)
- Purpose: Public API contract for bcache engines, block access, flush/invalidate, byte helpers, fd table mapping.
- Important symbols/configuration: `struct io_engine`, `struct block` (public fields: `di`, `index`, `data`), `GF_ZERO`, `GF_DIRTY`.
- Dependencies: `libdevmapper` list types, Linux/fs types, stdint/stdbool.
- Integration role: Boundary between cache implementation and device/metadata callers.
- Risks: API assumes strict get/put discipline; misuse of flags or missing flush/invalidate before fd changes can corrupt expectations.
- Study notes: Header comments document intended prefetch usage and ownership semantics (engine ownership transfers into `bcache_create`).

### [sources/base-system/lvm2/lib/device/dev-cache.c](/home/sansha/Github/learn_archlinux/sources/base-system/lvm2/lib/device/dev-cache.c)
- Purpose: Global in-memory device discovery/index/cache for names, devnos, aliases, and VGID/LVID reverse mappings.
- Important symbols/configuration: static `_cache` singleton; `_insert_dev`, `_add_alias`, `_compare_paths`, scan/index functions (`dev_cache_scan`, `_dev_cache_index_devs`), DM cache (`dm_devs_cache_*`), setup flows (`setup_devices*`).
- Dependencies: radix trees, dm hash/list/pool, config, sysfs, optional udev, device-id layer, label scanning hooks.
- Integration role: Central registry every command uses to resolve device paths and filter allowed devices (`devices file`, `--devices`, udev/sysfs state).
- Risks: Large mutable global state; alias/path staleness handled reactively; many edge paths for LV churn and non-standard `/dev` layouts; command behavior depends on lock timing for devices file.
- Study notes: Read in layers: init/exit, scan/insert, lookup/repair, devices-file setup, VGID/LVID indexing.

### [sources/base-system/lvm2/lib/device/dev-cache.h](/home/sansha/Github/learn_archlinux/sources/base-system/lvm2/lib/device/dev-cache.h)
- Purpose: Public interface to device cache, iteration, DM active-device cache, setup flows, and sysfs helpers.
- Important symbols/configuration: `struct dev_filter`, `dev_iter`, `setup_devices*`, `dm_devs_cache_*`.
- Dependencies: `device.h`, `dev-type.h`, wrappers and command context.
- Integration role: Shared API across command execution, filtering, and metadata/label scan code.
- Risks: Callers must honor lifecycle (`dev_cache_init/exit`) and filter use-count behavior.
- Study notes: Header reveals two parallel concepts: device cache vs DM-active-dev cache.

### [sources/base-system/lvm2/lib/device/dev-dasd.c](/home/sansha/Github/learn_archlinux/sources/base-system/lvm2/lib/device/dev-dasd.c)
- Purpose: Detect whether DASD device is CDL-formatted via ioctl.
- Important symbols/configuration: local copy of `dasd_information2_t`, `BIODASDINFO2`, `DASD_FORMAT_CDL`.
- Dependencies: Linux `ioctl`, `dev_open_readonly`/`dev_close`.
- Integration role: Used by partitioning/type logic to treat DASD with special rules.
- Risks: Linux/s390-specific behavior; ioctl failure path logs but falls back to “not CDL”.
- Study notes: Non-Linux build returns 0 stub.

### [sources/base-system/lvm2/lib/device/dev-ext-udev-constants.h](/home/sansha/Github/learn_archlinux/sources/base-system/lvm2/lib/device/dev-ext-udev-constants.h)
- Purpose: Canonical udev property/sysfs attribute key names consumed by LVM.
- Important symbols/configuration: `ID_FS_TYPE`, `DM_MULTIPATH_DEVICE_PATH`, `ID_PART_TABLE_TYPE`, `DEVTYPE`, `DEVLINKS`, `size`.
- Dependencies: none beyond preprocessor.
- Integration role: Keeps string constants centralized across md/mpath/partition detection code.
- Risks: Drift vs udev rules naming would silently weaken detection logic.
- Study notes: Distinguishes multipath indicators and RAID/member semantics.

### [sources/base-system/lvm2/lib/device/dev-ext.c](/home/sansha/Github/learn_archlinux/sources/base-system/lvm2/lib/device/dev-ext.c)
- Purpose: Pluggable external device-info handle manager (currently none/udev).
- Important symbols/configuration: registry table `_ext_registry`, `dev_ext_enable/disable/get/release`, `EXT_REGISTER`.
- Dependencies: optional libudev, device struct ext fields.
- Integration role: Abstraction layer used by type-detection code to query external metadata without hard-coding source details.
- Risks: Handle lifecycle errors can leak/stale-handle; behavior varies by compile flags.
- Study notes: `dev_ext_get` attaches lazily; `dev_ext_release` detaches explicitly and logs transitions.

### [sources/base-system/lvm2/lib/device/dev-io.c](/home/sansha/Github/learn_archlinux/sources/base-system/lvm2/lib/device/dev-io.c)
- Purpose: Device IO primitives: open/close policy, size/read-ahead discovery, discard, flush.
- Important symbols/configuration: `_dev_size_seqno` cache invalidation, `dev_open_flags` logic (`O_DIRECT`, `O_NOATIME`, RW/EXCL upgrade), ioctl use (`BLKGETSIZE64`, `BLKRAGET`, `BLKDISCARD`).
- Dependencies: `device.h`, metadata/memlock infra, Linux block ioctls, standard POSIX file APIs.
- Integration role: Base transport for all higher-level reads/writes and signature checks.
- Risks: Complex fd/open_count state transitions; path may change between cache and open (`fstat` guard mitigates); ioctl availability differs by platform/kernel.
- Study notes: Understand `dev_open_flags` + `_dev_close` first; many other modules assume these semantics.

### [sources/base-system/lvm2/lib/device/dev-luks.c](/home/sansha/Github/learn_archlinux/sources/base-system/lvm2/lib/device/dev-luks.c)
- Purpose: Lightweight LUKS signature detector.
- Important symbols/configuration: `LUKS_SIGNATURE` (`"LUKS\xba\xbe"`), reads at offset 0.
- Dependencies: `dev_read_bytes`, `memcmp`.
- Integration role: Used in signature detection/wiping pipeline.
- Risks: Only checks initial magic; not full header validation.
- Study notes: Returns `-1` on read error, `0/1` on no/yes signature.

### [sources/base-system/lvm2/lib/device/dev-lvm1-pool.c](/home/sansha/Github/learn_archlinux/sources/base-system/lvm2/lib/device/dev-lvm1-pool.c)
- Purpose: Detect legacy on-disk formats: LVM1 PV metadata and pool label format.
- Important symbols/configuration: `struct pv_disk`, `dev_is_lvm1`; pool constants (`POOL_MAGIC`, `POOL_VERSION`) and `pool_label_in` endian normalization.
- Dependencies: byte-order helpers from `xlate.h`, generic device/type headers.
- Integration role: Legacy signature recognition during scans/wipes/import compatibility.
- Risks: Packed struct parsing relies on fixed historical layout; malformed buffers may produce false positives/negatives if caller doesn’t size/read correctly.
- Study notes: `pool_label_in` converts raw bytes to host-endian fields before checks.

### [sources/base-system/lvm2/lib/device/dev-md.c](/home/sansha/Github/learn_archlinux/sources/base-system/lvm2/lib/device/dev-md.c)
- Purpose: Detect MD/RAID membership and properties (superblocks, stripe width, metadata placement).
- Important symbols/configuration: MD magic checks at multiple offsets/versions, IMSM/DDF checks, optional udev shortcut, sysfs helpers for `chunk_size`, `level`, `raid_disks`, `metadata_version`.
- Dependencies: device IO helpers, crc helper, optional libudev/ext constants, sysfs.
- Integration role: Prevents unsafe PV use of RAID components and supplies MD topology inputs.
- Risks: “full” scan tradeoff (extra end-of-device reads); mixed endian/CRC handling; sysfs format assumptions.
- Study notes: `dev_is_md_component` combines native + optional udev; full detection is intentionally command-dependent.

### [sources/base-system/lvm2/lib/device/dev-mpath.c](/home/sansha/Github/learn_archlinux/sources/base-system/lvm2/lib/device/dev-mpath.c)
- Purpose: Detect multipath component devices and related WWID handling/cache.
- Important symbols/configuration: hash tables `_minor_hash_tab`/`_wwid_hash_tab`, multipath config parsing (`blacklist`, `blacklist_exceptions`), sysfs holders traversal, UUID prefix `mpath-`, optional udev checks.
- Dependencies: device-id/wwid readers, DM ioctl helpers, sysfs, optional libudev, dm pool/hash/list.
- Integration role: Filters out component paths so LVM prefers multipath DM devices, avoiding duplicate/unsafe device selection.
- Risks: Parsing multipath config is best-effort and format-sensitive; cache globals are process-wide; correctness depends on sysfs/udev consistency.
- Study notes: Detection path order is sysfs holders -> wwids file match -> udev property fallback.

### [sources/base-system/lvm2/lib/device/dev-swap.c](/home/sansha/Github/learn_archlinux/sources/base-system/lvm2/lib/device/dev-swap.c)
- Purpose: Detect swap/hibernate signatures across possible page-size-aligned offsets.
- Important symbols/configuration: signatures `SWAP-SPACE`, `SWAPSPACE2`, suspend signatures; probes page sizes 4K..64K (except 32K) near page end.
- Dependencies: `dev_get_size`, `dev_read_bytes`, Linux-only compile path.
- Integration role: Signature wiping/protection logic before LVM writes metadata.
- Risks: Heuristic scan; nonstandard layouts may evade detection.
- Study notes: Returns offset where signature found via `offset_found`.

### [sources/base-system/lvm2/lib/device/dev-type.c](/home/sansha/Github/learn_archlinux/sources/base-system/lvm2/lib/device/dev-type.c)
- Purpose: Device classification and topology logic: majors/types, partitionability, signatures, subsystem identification, blkid-based wiping, sysfs topology attrs.
- Important symbols/configuration: `dev_known_types`, `create_dev_types`, partition-table checks (MBR/GPT), `dev_get_primary_dev`, `wipe_known_signatures` (blkid or native fallback), topology getters (`alignment_offset`, `minimum_io_size`, etc.).
- Dependencies: config, bcache/label/device IO/type modules, optional blkid/udev, sysfs/proc parsing.
- Integration role: Policy engine used widely by scanning/filtering/wiping and command safety decisions.
- Risks: Very broad responsibility with many compile-time feature branches; correctness depends on kernel/sysfs/proc formats and external tool behavior.
- Study notes: Key split is “native probing” vs “external metadata (udev/blkid)”; both are conditionally combined.

### [sources/base-system/lvm2/lib/device/dev-type.h](/home/sansha/Github/learn_archlinux/sources/base-system/lvm2/lib/device/dev-type.h)
- Purpose: Public declarations for device-type detection, signature checks, partition/topology queries, and wiping APIs.
- Important symbols/configuration: `struct dev_types`, major constants, signature type bitmask (`TYPE_*`), probe function prototypes.
- Dependencies: `device.h`, metadata/label exported types.
- Integration role: Contract consumed by command logic and scan/wipe modules.
- Risks: API surface is large; misuse of probes (full vs partial checks) can change safety/performance tradeoffs.
- Study notes: Header cleanly groups capabilities by concern (subsystem, signatures, partitioning, topology).

### [sources/base-system/lvm2/lib/device/dev_util.c](/home/sansha/Github/learn_archlinux/sources/base-system/lvm2/lib/device/dev_util.c)
- Purpose: Small list utility helpers for `device_list` and `device_id_list`.
- Important symbols/configuration: add/find/remove functions for list membership by `struct device *`.
- Dependencies: dm list and pool alloc.
- Integration role: Shared utility used by higher-level cache/device-id flows.
- Risks: Linear search; caller must manage ownership/lifetime of list nodes/memory pool.
- Study notes: Straightforward helpers, no hidden side effects beyond list mutation.

### [sources/base-system/lvm2/lib/device/device-types.h](/home/sansha/Github/learn_archlinux/sources/base-system/lvm2/lib/device/device-types.h)
- Purpose: Defines static known device-type descriptor structure used by dev-type registration.
- Important symbols/configuration: `dev_known_type_t`, `DEV_KNOWN_NAME_LEN`, extern `dev_known_types`.
- Dependencies: stdint only.
- Integration role: Shared type metadata table interface between declaration and implementation.
- Risks: Name-length cap and static table approach require careful maintenance for new kernel driver names.
- Study notes: Simple schema: `(name, max_partitions, description)`.

### [sources/base-system/lvm2/lib/device/device.h](/home/sansha/Github/learn_archlinux/sources/base-system/lvm2/lib/device/device.h)
- Purpose: Core device model and device-IO/public helper declarations used across LVM device stack.
- Important symbols/configuration: `struct device` fields/flags (`DEV_*`), external handle model (`dev_ext_t`), WWID/dev-id structs, IO reason enum, open/read/write utility prototypes.
- Dependencies: libdevmapper lists, ID types, POSIX types.
- Integration role: Foundational shared contract tying together dev-cache, dev-io, type detection, IDs, and metadata operations.
- Risks: Many mutable flags encode state machine behavior; incorrect flag transitions or mixed callers can cause subtle bugs.
- Study notes: Understand `struct device` state fields (`fd`, `open_count`, `bcache_*`, flags, aliases/ids/wwids) before tracing any higher-level flow.

