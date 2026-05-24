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
