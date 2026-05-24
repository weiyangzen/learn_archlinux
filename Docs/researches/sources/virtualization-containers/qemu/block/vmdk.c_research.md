# Research: sources/virtualization-containers/qemu/block/vmdk.c

Source group: `group-036084-0ce6df5f49fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/block/vhdx.c`
**Purpose**
- Implements QEMU’s VHDX block driver runtime: probe/open/close, read/write paths, integrity checks, and image creation.
- Handles VHDX on-disk objects: headers, region tables, metadata table, BAT, and journaling/log interactions.

**Important symbols / configuration**
- Driver entrypoints: `vhdx_probe`, `vhdx_open`, `vhdx_co_readv`, `vhdx_co_writev`, `vhdx_co_create`, `vhdx_co_check`.
- Integrity helpers: `vhdx_update_checksum`, `vhdx_checksum_is_valid`, header sequencing via `vhdx_update_headers`.
- Layout parsing: `vhdx_parse_header`, `vhdx_open_region_tables`, `vhdx_parse_metadata`.
- Allocation/mapping: `vhdx_block_translate`, `vhdx_allocate_block`, `vhdx_update_bat_table_entry`, `vhdx_calc_bat_entries`.
- Create options: `log_size`, `block_size`, `block_state_zero`, `subformat` (`dynamic`/`fixed`).

**Dependencies**
- QEMU block core APIs (`bdrv_*`, `blk_*`), coroutine I/O, QAPI option conversion, endian helpers, CRC32C, UUID generation.
- Externalized log handling via `vhdx_parse_log` / `vhdx_log_write_and_flush` (declared in header, implemented elsewhere).

**Integration role**
- Registered as format driver `bdrv_vhdx`; provides format-specific semantics to generic block layer.
- Adds migration blocker explicitly: live migration unsupported for VHDX nodes.

**Risks / edge cases**
- Differencing/parent VHDX not supported (`VHDX_PARAMS_HAS_PARENT` paths return `-ENOTSUP`).
- Logical sector size currently restricted to `512` only.
- Checksum routines temporarily mutate buffers (explicitly noted as unsafe for concurrent shared-buffer use).
- Strong format validation can reject non-conforming images; BAT offset/range checks detect truncation/corruption.
- Complex write path rollback logic (BAT restore on failure) is correctness-critical.

**Study notes**
- Good file to study VHDX spec-to-implementation mapping and metadata/BAT invariants.
- Follow create flow: headers → region table/BAT → metadata; then compare open-time validation path.

---

### FILE: `sources/virtualization-containers/qemu/block/vhdx.h`
**Purpose**
- Defines VHDX on-disk structs, constants, flags, state containers, and cross-file function contracts.

**Important symbols / configuration**
- On-disk structures: `VHDXHeader`, `VHDXRegionTableHeader/Entry`, metadata/log structs, `VHDXFileParameters`.
- Core constants: header offsets/sizes, signatures (`VHDX_FILE_SIGNATURE`, `VHDX_REGION_SIGNATURE`, etc.), BAT bit masks/states.
- Runtime state: `BDRVVHDXState` (headers, region/metadata/BAT info, log state, locking, migration blocker).
- Endian helpers for GUID and structure import/export prototypes.

**Dependencies**
- QEMU units/types and block core (`BlockDriverState`, `CoMutex`, `Error`, QLIST).
- Serialization helpers implemented in companion source files.

**Integration role**
- Shared contract between `vhdx.c` and other VHDX modules (notably log and LE import/export helpers).
- Encodes spec constraints used by parser/creator and I/O paths.

**Risks / edge cases**
- Many fields are packed and endian-sensitive; misuse can silently corrupt metadata.
- BAT/state bit semantics are subtle (reserved bits, MB-aligned offset encoding).

**Study notes**
- Read this first to decode `vhdx.c`; especially BAT/state constants and metadata-required flags.

---

### FILE: `sources/virtualization-containers/qemu/block/vmdk.c`
**Purpose**
- Full VMDK block driver: supports descriptor-based multi-extent layouts, sparse/flat extents, stream-optimized compressed mode, and creation workflows.

**Important symbols / configuration**
- Driver entrypoints: `vmdk_open`, `vmdk_co_preadv`, `vmdk_co_pwritev`, `vmdk_co_create_opts`, `vmdk_co_create`.
- Core state: `BDRVVVmdkState`, `VmdkExtent`, `VmdkMetaData`.
- Extent parsing/opening: `vmdk_parse_extents`, `vmdk_open_vmdk4`, `vmdk_open_vmfs_sparse`, `vmdk_open_se_sparse`.
- Mapping/update path: `get_cluster_offset`, `vmdk_L2update`, COW helper `get_whole_cluster`.
- Descriptor/CID handling: `vmdk_read_cid`, `vmdk_write_cid`, `vmdk_is_cid_valid`.
- Create options include adapter type, subformat, backing file, hardware/tools versions, zeroed grain.

**Dependencies**
- QEMU block graph/child APIs, coroutine I/O, backing-chain logic, QAPI enums/options.
- zlib (`compress`/`uncompress`) for stream-optimized grains.

**Integration role**
- Registered as `bdrv_vmdk`; integrates multi-child extent files into a single block node.
- Reports image-specific info (`vmdk_get_specific_info`) and block-status mapping.

**Risks / edge cases**
- Complex descriptor parsing and relative path resolution; malformed descriptors can fail open.
- CID mismatch invalidates backing-chain reads (data consistency protection).
- seSparse write/journal replay unsupported; effectively constrained behavior.
- Compressed extent writes are constrained (whole-cluster/marker semantics).
- Extent/L1/L2 size sanity checks prevent huge allocations and corrupted metadata use.

**Study notes**
- Key learning path: descriptor parsing → extent model → cluster mapping (`get_cluster_offset`) → read/write behavior.
- Compare zero-write path (`zeroed_grain`) vs normal allocation/COW to understand optimization limits.

---

### FILE: `sources/virtualization-containers/qemu/block/vpc.c`
**Purpose**
- Implements legacy VHD/VPC driver (Connectix/Microsoft Virtual PC format): fixed/dynamic open, sparse BAT handling, read/write, and image creation.

**Important symbols / configuration**
- On-disk structs: `VHDFooter`, `VHDDynDiskHeader`.
- Driver entrypoints: `vpc_probe`, `vpc_open`, `vpc_co_preadv`, `vpc_co_pwritev`, `vpc_co_create`.
- Sparse mapping/allocation: `get_image_offset`, `alloc_block`, `rewrite_footer`.
- Size/geometry logic: `calculate_geometry`, `calculate_rounded_image_size`, `vpc_ignore_current_size`.
- Runtime/create options: `force_size_calc` (`chs` vs `current_size`), `force_size`, `subformat` (`dynamic`/`fixed`).

**Dependencies**
- QEMU block core/coroutine APIs, QAPI option conversion, UUID generation, endian helpers.
- Uses block child protocol and migration blocker APIs.

**Integration role**
- Registered as `bdrv_vpc`; provides compatibility with older VHD ecosystems.
- Exposes strong runtime option `force_size_calc` to control size interpretation behavior.

**Risks / edge cases**
- CHS-vs-current_size heuristics are compatibility-sensitive across creators (Virtual PC vs Hyper-V/tooling).
- Dynamic disk writes update BAT/footer in-place; interruption windows can corrupt metadata consistency.
- Strict checksum/header validation and EOF checks detect truncation/corruption.
- Max size constraints (2040 GiB effective limit) and geometry representability can reject user sizes.

**Study notes**
- Focus on compatibility heuristics and how they influence visible size.
- Sparse write path is straightforward but metadata-order dependent (bitmap/BAT/footer update sequence).

