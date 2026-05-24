# Research: sources/base-system/e2fsprogs/e2fsck/pass1b.c

Source group: `group-001510-61f00f5cd164`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/e2fsprogs/e2fsck/mtrace.h`
- **Purpose:** Legacy GNU malloc/mtrace interface header; declares allocation APIs, debug hooks, tracing/stat APIs, and (under `_MALLOC_INTERNAL`) allocator internals.
- **Important symbols/config:**
  - Compatibility macros: `__P`, `__ptr_t`, fallback `size_t`/`ptrdiff_t`.
  - Public hooks/APIs: `__morecore`, `__default_morecore`, `__malloc_initialized`, `__free_hook`, `__malloc_hook`, `__realloc_hook`, `mcheck()`, `mtrace()`, `mstats()`.
  - Internal allocator model (`_MALLOC_INTERNAL`): `BLOCKSIZE`, `HEAP`, `malloc_info`, `_heapinfo`, `_fraghead`, `_aligned_blocks`, usage counters.
- **Dependencies:** C std headers (`stddef.h`, `string.h`, `limits.h`), libc allocator behavior assumptions.
- **Integration role:** Debug/instrumentation surface for memory tracing; in this codebase it aligns with optional `MTRACE` instrumentation paths in fsck passes.
- **Risks:** Very old portability layer (K&R/ANSI toggles, redefining `const`/types) can conflict with modern toolchains; allocator-hook assumptions are non-portable in newer libc environments.
- **Study notes:** Treat as compatibility/debug plumbing, not core fsck logic; focus on hook contracts and `mstats` structure if tracing memory issues.

## `sources/base-system/e2fsprogs/e2fsck/pass1.c`
- **Purpose:** Primary inode-table scan pass. Validates inode/block metadata, records global maps, queues/fixes corruption, and prepares data for later passes.
- **Important symbols/config:**
  - Main entry: `e2fsck_pass1`.
  - Core validators/repair paths: `check_blocks`, `process_block`, `process_bad_block`, `check_ext_attr`, `check_ea_in_inode`, `check_inode_extra_space`, `fix_inline_data_extents_file`, `handle_htree`.
  - Data structures: `process_block_struct`, `process_inode_block`, global `inodes_to_process`.
  - Feature/option gates: extents, inline data, casefold, ea_inode, bigalloc, metadata_csum, huge_file, largedir, shared_blocks; `E2F_OPT_*` controls (preen/no/unshare/etc).
- **Dependencies:** `ext2fs` APIs (inode scan, extent/xattr ops, bitmaps, dblist), `problem.h` prompt/fix engine, quota/encryption/refcount helpers.
- **Integration role:** Produces `inode_used_map`, `inode_dir_map`, `inode_reg_map`, duplicate-block map, directory block list, EA/encryption accounting; triggers pass1b flow when duplicates exist; sets restart/abort flags used globally.
- **Risks:** Very high branch complexity and state mutation; many “fix then continue” paths, checksum-ignore toggling, endian-specific extent handling, and restart semantics (`E2F_FLAG_RESTART*`) can hide regressions.
- **Study notes:** Read top-down via `e2fsck_pass1` loop, then deep-dive block paths (`check_blocks*`), then EA/extents logic; map each `PR_*` code to a repair decision point.

## `sources/base-system/e2fsprogs/e2fsck/pass1b.c`
- **Purpose:** Duplicate-block reconciliation pipeline (passes 1B/1C/1D): discover duplicate claimers, resolve inode paths, then clone or delete conflicted files.
- **Important symbols/config:**
  - Orchestrator: `e2fsck_pass1_dupblocks`.
  - Passes: `pass1b` (collect), `pass1c` (find parents), `pass1d` (resolve).
  - State stores: `clstr_dict` (cluster→owners), `ino_dict` (inode→dup info), `inode_dup_map`.
  - Repair actions: `clone_file`, `delete_file`, per-block callbacks (`process_pass1b_block`, `clone_file_block`, `delete_file_block`).
- **Dependencies:** `support/dict.h`, pass1-built maps (`block_dup_map`, `block_metadata_map`, inode maps), ext2fs iterators and block allocators.
- **Integration role:** Consumes pass1 duplicate map and updates allocation/accounting so later passes see consistent ownership; may clear shared-block feature after successful unshare.
- **Risks:** Potentially heavy memory use on large duplicate sets; complex delayed badcount updates during cloning; failure paths can fall back to deletion or invalid filesystem state.
- **Study notes:** Track lifecycle of a duplicate cluster through dict insert, reporting, clone/delete, and `block_dup_map` decrement logic.

## `sources/base-system/e2fsprogs/e2fsck/pass2.c`
- **Purpose:** Directory-structure validation and repair. Checks dirent format, inode references, `.`/`..`, filetype, encoding/encryption consistency, and htree integrity.
- **Important symbols/config:**
  - Entry: `e2fsck_pass2`.
  - Per-block validators: `check_dir_block`/`check_dir_block2`, `check_dot`, `check_dotdot`, `check_name`, `check_filetype`, `parse_int_node`, `salvage_directory`.
  - HTree helpers: `special_dir_block_cmp`, `update_parents`, `htree_depth`, `clear_htree`.
  - Repair helpers: `allocate_dir_block`, `deallocate_inode`, `e2fsck_process_bad_inode`.
- **Dependencies:** pass1 outputs (`dblist`, inode maps, encrypted/casefold info), ext2fs dir/hash/xattr APIs, dict for duplicate dirent detection.
- **Integration role:** Builds/updates parent and link-count context for pass3; may schedule directory rehashing; frees pass1-only structures (`inode_bad_map`, `inode_reg_map`, encryption/casefold caches).
- **Risks:** Salvage logic can intentionally drop/merge entries; inline-data and endian swab paths are subtle; htree checksum/shape repairs may trigger later rehash and restart behavior.
- **Study notes:** Follow the `check_dir_block` state machine (`dot_state`, `offset`, `dir_modified`) and separate leaf-dirent validation from htree node validation.

## `sources/base-system/e2fsprogs/e2fsck/pass3.c`
- **Purpose:** Ensures directory connectivity to root, repairs broken parent chains/loops, and maintains `/lost+found` for reconnection targets.
- **Important symbols/config:**
  - Entry: `e2fsck_pass3`.
  - Core routines: `check_root`, `check_directory`, `fix_dotdot`, `e2fsck_get_lost_and_found`, `e2fsck_reconnect_file`.
  - Expansion path: `e2fsck_expand_directory` + `expand_dir_proc` for growing `/lost+found`.
  - Tracking maps: `inode_done_map`, `inode_loop_detect`.
- **Dependencies:** pass2 dir-info graph and inode maps, ext2fs link/dir/block APIs, quota accounting helpers.
- **Integration role:** Finalizes directory tree integrity and reconnects orphans/disconnected dirs before later link-count reconciliation; may trigger restart if structural prerequisites change.
- **Risks:** Reparenting and lost+found recreation are high-impact metadata changes; loop detection uses a two-phase heuristic (cheap pass then bitmap pass) with restart implications.
- **Study notes:** Understand parent-chain traversal/termination conditions first; then inspect how `fix_dotdot` and reconnect operations synchronize inode counts and dir_info state.

