# Research: sources/base-system/systemd/src/repart/repart.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/systemd/src/repart/repart.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/systemd/src/repart/repart.c/chunk-91e8ecd0a7f7-00001-of-00002_research.md` |
| 2 | 262144-471311 | `Docs/researches/chunks/sources/base-system/systemd/src/repart/repart.c/chunk-91e8ecd0a7f7-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-91e8ecd0a7f7-00001-of-00002`

## `sources/base-system/systemd/src/repart/repart.c` (chunk `91e8ecd0a7f7-00001-of-00002`)

### Purpose
Core implementation of `systemd-repart` orchestration for GPT-based image/disk repartitioning: parse partition definition files, model current vs desired layout, allocate/grow/place partitions, wipe/discard/copy/format/encrypt data, and emit progress/output (table, bar, sd_notify, varlink).

### Important symbols and configuration
- **Global CLI/config state (`arg_*`)**: disk source/target, dry-run, empty-disk policy, filters/defer lists, sector/grain sizing, TPM2/OpenSSL material, fstab/crypttab generation toggles, verity settings, etc.
- **Key enums**:
  - Disk behavior: `EmptyMode`, `AppendMode`, `FilterPartitionsType`
  - Security/layout: `EncryptMode`, `IntegrityMode`, `IntegrityAlg`, `EncryptKDF`, `VerityMode`, `MinimizeMode`
  - Runtime progress: `ProgressPhase`
- **Core structs**:
  - `Partition`: desired/current GPT+FS+crypto+copy metadata; sibling/supplement relationships.
  - `Context`: global repartition run state, fdisk context, free areas, locking/progress channels.
  - `FreeArea`: allocatable gaps with accounting.
  - IO targets: `PartitionTarget`, `BlockPartition`, `DecryptedPartitionTarget`.
- **Hard-coded sizing constants**:
  - `DEFAULT_MIN_SIZE`, `HARD_MIN_SIZE`, ESP minima (`ESP_MIN_SIZE`, `ESP_MIN_SIZE_4K`), LUKS overhead (`LUKS2_METADATA_*`), GPT metadata estimate, default FS sector size.

### Dependencies and external interfaces
- Heavy integration with **systemd internals** (`conf-parser`, `fdisk-util`, `mkfs-util`, `tpm2-util`, `varlink`, `sd-daemon`, etc.).
- Optional feature gates:
  - **libcryptsetup** (`HAVE_LIBCRYPTSETUP`) for LUKS/verity
  - **TPM2** (`HAVE_TPM2`) for sealing/enrollment
  - **OpenSSL** (`HAVE_OPENSSL`) for PKCS7 verity signatures
  - **libblkid** (`HAVE_BLKID`) for signature wiping
- Kernel/device interfaces:
  - `BLKDISCARD`, `dm-crypt`, `blkpg` partition add/resize, loop devices, flock-based device locking.

### Integration role in the flow
- **Definition ingestion**: `context_read_definitions()` + `partition_read_definition()` parse `.conf` + drop-ins, validate cross-option constraints, build relationships (verity siblings, supplement target).
- **Disk state load**: `context_load_partition_table()` imports existing GPT (or initializes fresh), maps existing partitions to definitions, discovers free areas.
- **Allocation engine**:
  - First-fit minimum placement: `context_allocate_partitions()`
  - Supplement unmerge fallback: `context_unmerge_and_allocate_partitions()`
  - Weighted growth distribution phases: `context_grow_partitions_*()`
  - Final offsets/part numbers: `context_place_partitions()`
- **Execution primitives**:
  - wipe/discard (`context_wipe_*`)
  - block copy with progress (`context_copy_blocks()`, `progress_bytes()`)
  - encryption (`partition_encrypt()`)
  - verity hash/signature generation (`partition_format_verity_hash/sig()`)
- **Output/observability**: text/JSON table dumps, partition bar visualization, sd_notify + varlink progress events.

### Risks and edge cases visible in this chunk
- **Complex option interaction surface**: many mutual exclusions (e.g., `CopyBlocks` vs `Format`/populate, verity/encryption constraints, supplement restrictions); misconfiguration risk is high but mostly guarded.
- **Overflow-sensitive arithmetic**: code uses `INC_SAFE`, `LESS_BY`, `round_*` and checks, but sizing logic remains intricate.
- **Partial/offline crypto paths**: separate online/offline LUKS flows, TPM policy modes, and integrity constraints increase failure modes.
- **Device mutability race/compatibility**: blkpg/loop fallbacks, partscan detection, discard behavior (`EOPNOTSUPP`, `EBUSY`) indicate platform-dependent behavior.
- **State coupling**: `supplement_for`/`suppressing` and `siblings[]` links require careful lifecycle handling (`partition_unlink_supplement`).

### Study notes
- Treat this file as the **control plane** for repart: parse → validate → model → allocate → realize.
- For deeper understanding, trace these call chains first:
  1. `context_read_definitions` → `partition_read_definition`
  2. `context_load_partition_table` → allocation/growth/place trio
  3. `context_copy_blocks` + `partition_encrypt` + verity formatters
- This chunk ends mid-function (`do_copy_files`), so filesystem population internals and later write/commit stages are incomplete in this view.

### Chunk 2: `chunk-91e8ecd0a7f7-00002-of-00002`

## `sources/base-system/systemd/src/repart/repart.c` (chunk `00002/00002`)

### Purpose
This chunk is the execution core of `systemd-repart`: it turns parsed partition definitions into concrete disk/image mutations, including filesystem population, optional encryption/verity artifacts, GPT writes, split outputs, and optional El Torito metadata.

### Important symbols and configuration
- Population pipeline:
  - `do_copy_files()`, `do_make_directories()`, `do_make_symlinks()`, `do_make_validatefs_xattrs()`
  - `partition_populate_directory()` (prepare tree for mkfs `--root` mode)
  - `partition_populate_filesystem()` (mount in private mount namespace and populate live FS)
- Btrfs-specific:
  - `make_subvolumes_read_only()`, `set_default_subvolume()`
  - `append_btrfs_subvols()`, `append_btrfs_inode_flags()`, `finalize_extra_mkfs_options()`
  - `context_block_device_replace()`, `context_btrfs_replace_resize()`, rollback via `context_btrfs_replace_back()`
- Formatting and partition-table mutation:
  - `context_mkfs()` (mkfs + populate + encryption + verity side partitions)
  - `context_mangle_partitions()` + `set_gpt_flags()` + `partition_merge_flags()`
  - `context_write_partition_table()` (wipe/discard/copy/mkfs/replace/write/partscan orchestration)
- Identity derivation:
  - `partition_acquire_uuid()` (HMAC-SHA256 seeded deterministic UUIDs, uniqueness fallback random)
  - `partition_acquire_label()`, `context_acquire_partition_uuids_and_labels()`
- CopyBlocks discovery/security:
  - `resolve_copy_blocks_auto*()`, `context_open_copy_block_paths()`
  - Explicit confinement behavior via `restrict_devno` (`--root`, `--image`, unrestricted host mode)
- Size/minimization:
  - `context_minimize()` (pre-build filesystems, estimate minimal size, turn into `copy_blocks`)
  - `determine_auto_size()`, `resize_backing_fd()`, `resize_pt()`
- Auxiliary outputs:
  - `context_fstab()`, `context_crypttab()`, `context_split()`
- El Torito:
  - `write_primary_descriptor()`, `write_eltorito_descriptor()`, `write_boot_catalog()`, `write_directories()`, `write_eltorito()`
  - `context_verify_eltorito_overlap()`, `context_find_esp_offset()`, `context_write_eltorito()`
- Interfaces:
  - CLI: `parse_argv()`, `run()`
  - Varlink API: `vl_method_list_candidate_devices()`, `vl_method_run()`, `vl_server()`

### Dependencies
- Heavy use of systemd internal utility layers (path chasing, copy helpers, logging, temp files, loop handling).
- External/optional libs and subsystems:
  - `libfdisk` (GPT read/write/mangle),
  - `libblkid` (auto source partition inspection, guarded by `HAVE_BLKID`),
  - btrfs ioctls/helpers,
  - OpenSSL (`HAVE_OPENSSL`) for cert/private-key handling,
  - udev `sd_device`,
  - varlink server/runtime,
  - TPM2 option parsing/utilities.

### Integration role
This is the top-level orchestrator tying together:
1. Input policy/flags (`parse_argv`)
2. Context and source discovery (`find_root`, definitions, seed, copy sources)
3. Planning (`context_ponder`, size logic, minimization)
4. Execution (`context_write_partition_table`, `context_write_eltorito`, `context_split`)
5. Service mode equivalent (`vl_method_run`) with similar flow and structured error mapping.

### Risks and edge cases
- Highly destructive path (`context_write_partition_table`) if not in dry-run; correctness depends on ordering and rollback behavior.
- Btrfs replace rollback is best-effort; failures can leave filesystem on new device (`context_btrfs_replace_back` warning path).
- `context_split()` reads entire verity-sig partition into memory (`malloc(p->new_size)`), sensitive to unexpectedly large partition size.
- Security boundary is nuanced for CopyBlocks auto-discovery; correctness of `restrict_devno` handling is critical.
- Multiple flows branch on filesystem capabilities (`mkfs --root`, loop availability, read-only FS behavior), so behavior differs materially across formats/tools.

### Study notes
- For understanding the full lifecycle, read this chunk in order: `run()` -> helper phases it calls.
- Cross-reference first half of `repart.c` for data structures (`Context`, `Partition`) and earlier planning/allocation helpers used here.
- If auditing safety, focus on:
  - `context_write_partition_table()` sequencing and error paths,
  - CopyBlocks confinement (`resolve_copy_blocks_auto*`, `context_open_copy_block_paths`),
  - minimize-to-copy-blocks conversion (`context_minimize`).
