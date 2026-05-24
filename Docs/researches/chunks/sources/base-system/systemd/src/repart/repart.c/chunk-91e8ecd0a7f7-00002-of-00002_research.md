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
