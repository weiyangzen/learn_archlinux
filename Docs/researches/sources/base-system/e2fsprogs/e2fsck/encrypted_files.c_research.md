# Research: sources/base-system/e2fsprogs/e2fsck/encrypted_files.c

Source group: `group-001509-de654cd8b38d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/e2fsprogs/e2fsck/Android.bp`
- **Purpose:** Soong build definition for Android variants of `e2fsck`.
- **Important symbols/config:** `cc_defaults { name: "e2fsck-defaults" }`; shared/static lib list `e2fsck_libs`; targets `e2fsck`, `e2fsck_static`, `e2fsck_ramdisk`; `required: ["badblocks"]`.
- **Dependencies:** `libext2fs`, `libext2_blkid`, `libext2_com_err`, `libext2_uuid`, `libext2_quota`, `libext2_e2p`.
- **Integration role:** Android packaging entrypoint; aligns source list with traditional Make build.
- **Risks:** Source list drift between Soong and `Makefile.in` can silently drop/duplicate modules across platforms.
- **Study notes:** `e2fsck_ramdisk` is static+ramdisk for early boot recovery scenarios.

## `sources/base-system/e2fsprogs/e2fsck/CHANGES`
- **Purpose:** Historical changelog (early 1990s entries).
- **Important symbols/config:** Mentions behavior/features for `-l`, `-L`, `-b`, `-B`, bad-block handling, `/lost+found`, root reallocation fixes.
- **Dependencies:** Documents interaction with `mke2fs`, `badblocks`, superblock/blocksize logic.
- **Integration role:** Explains why some legacy repair logic and CLI semantics exist.
- **Risks:** Very old entries only; not authoritative for modern behavior.
- **Study notes:** Useful for archaeology of pass2/blocksize assumptions and bad-block inode behavior.

## `sources/base-system/e2fsprogs/e2fsck/Makefile.in`
- **Purpose:** Autotools-era build/install/test recipe for `e2fsck` and helper tools.
- **Important symbols/config:** `OBJS`, `PROFILED_OBJS`, `LIBS/STATIC_LIBS`, targets `e2fsck`, `e2fsck.static`, `e2fsck.profiled`, test binaries (`tst_*`), install symlinks `fsck.ext{2,3,4}`.
- **Dependencies:** Links against ext2fs/com_err/blkid/uuid/e2p/support + system libs; uses `compile_et`, `SUBSTITUTE_UPTIME`.
- **Integration role:** Non-Android canonical build path and install semantics.
- **Risks:** Large manual dependency/footer is brittle; easy to desync object/source lists.
- **Study notes:** `fullcheck` runs internal unit-test style binaries for key subsystems.

## `sources/base-system/e2fsprogs/e2fsck/badblocks.c`
- **Purpose:** Import/update bad block lists into the ext filesystem bad-block inode.
- **Important symbols/config:** `read_bad_blocks_file()`, `check_bb_inode_blocks()`, `invalid_block()`, flags `E2F_OPT_PREEN`, `E2F_OPT_WRITECHECK`, `E2F_FLAG_ABORT`.
- **Dependencies:** `ext2fs_block_iterate`, `ext2fs_read_bb_inode`, `ext2fs_read_bb_FILE`, `ext2fs_update_bb_inode`, optional external `badblocks` command via `popen`.
- **Integration role:** Implements `-l/-L/-c` style workflows.
- **Risks:** Shell command construction via `sprintf` + `popen`; external tool dependency; abort flag propagation on failures.
- **Study notes:** It sanity-cleans existing bad-block inode entries before merge/replace.

## `sources/base-system/e2fsprogs/e2fsck/dirinfo.c`
- **Purpose:** Directory metadata cache (`ino`, `parent`, `dotdot`) used across passes.
- **Important symbols/config:** `struct dir_info_db`, `e2fsck_add_dir_info`, `e2fsck_get_dir_info`, iterator APIs, optional `CONFIG_TDB` scratch DB backend.
- **Dependencies:** `profile_*` options (`[scratch_files]`), `tdb` APIs, ext2 memory helpers.
- **Integration role:** Central for parent/`..` consistency checks and treewalk-based repairs.
- **Risks:** In-memory sorted-array insertion is O(n); TDB path introduces temp-file lifecycle/error paths.
- **Study notes:** `last_lookup` cache optimizes repeated inode lookups; TDB is auto-selected by threshold and config.

## `sources/base-system/e2fsprogs/e2fsck/dx_dirinfo.c`
- **Purpose:** Tracks indexed-directory (htree) specific state per inode.
- **Important symbols/config:** `struct dx_dir_info`, `e2fsck_add_dx_dir`, `e2fsck_get_dx_dir_info`, iterator/free helpers; `casefolded_hash` flag from `EXT4_CASEFOLD_FL`.
- **Dependencies:** Uses ext2 inode flags and ext2 memory/resize utilities.
- **Integration role:** Supports directory index validation/rehash logic in later passes.
- **Risks:** Same sorted-array O(n) insertion behavior; manual memory growth.
- **Study notes:** Separates generic dir tracking (`dirinfo.c`) from htree-specific block metadata arrays.

## `sources/base-system/e2fsprogs/e2fsck/e2fsck.8.in`
- **Purpose:** Main user man page template for CLI behavior.
- **Important symbols/config:** Documents options incl. `-E` extended options (`inode_count_fullmap`, `readahead_kb`, `check_encoding`, `unshare_blocks`, etc.), exit codes, signals.
- **Dependencies:** References runtime config (`e2fsck.conf`), related tools (`badblocks`, `e2undo`, `debugfs`, `e2image`).
- **Integration role:** Contract for administrators and boot scripts.
- **Risks:** CLI behavior can diverge if code changes without manpage updates.
- **Study notes:** Explicitly warns mounted-filesystem checks are generally unsafe except constrained `-n` cases.

## `sources/base-system/e2fsprogs/e2fsck/e2fsck.c`
- **Purpose:** Core context lifecycle and pass execution driver.
- **Important symbols/config:** `e2fsck_allocate_context`, `e2fsck_reset_context`, `e2fsck_free_context`, `e2fsck_run`; pass array includes `pass1`, `pass1e`, `pass2..5`.
- **Dependencies:** Heavy reliance on ext2fs alloc/free bitmap/icount/journal abstractions and subsystem free routines.
- **Integration role:** Orchestrator for all fsck passes and restart/abort semantics.
- **Risks:** Any missed cleanup in reset/free causes leaks/stale state across restarts; long list is maintenance-sensitive.
- **Study notes:** Time sanity heuristic marks `E2F_FLAG_TIME_INSANE` if clock appears pre-2010.

## `sources/base-system/e2fsprogs/e2fsck/e2fsck.conf.5.in`
- **Purpose:** Man page template for config file schema and semantics.
- **Important symbols/config:** Stanzas `[options]`, `[defaults]`, `[problems]`, optional `[scratch_files]`; extensive tuning keys for logging, readahead, optimization, problem handling.
- **Dependencies:** Tied to `profile` parser and problem-code framework in code.
- **Integration role:** Admin override surface without recompilation.
- **Risks:** Misconfiguration (especially `[problems]`) can suppress important repairs or produce unsafe behavior.
- **Study notes:** Logging supports `%` expansions and delayed-write behavior (`log_dir_wait`) for early boot.

## `sources/base-system/e2fsprogs/e2fsck/e2fsck.h`
- **Purpose:** Primary internal API + global state definition.
- **Important symbols/config:** `struct e2fsck_struct`, option/flag bitmasks (`E2F_OPT_*`, `E2F_FLAG_*`), pass identifiers, dir/dx structs, extent replay structs, function prototypes.
- **Dependencies:** ext2fs/blkid/profile/quota/journal compatibility headers.
- **Integration role:** Contract tying all e2fsck modules together.
- **Risks:** Monolithic header creates high coupling; bitmask/prototype drift can cause subtle cross-module breakage.
- **Study notes:** Clearly separates user-facing fsck exit codes from internal run-control flags.

## `sources/base-system/e2fsprogs/e2fsck/ea_refcount.c`
- **Purpose:** In-memory sorted map for EA block/inode refcounts.
- **Important symbols/config:** `ea_refcount_create/free/fetch/increment/decrement/store`, internal `get_refcount_el`, `refcount_collapse`, iterator functions.
- **Dependencies:** ext2 memory helpers and error codes.
- **Integration role:** Used for extended-attribute consistency and quota/reference checks.
- **Risks:** Array-based structure can degrade with very large key sets; collapse/resize paths must preserve sort invariants.
- **Study notes:** Includes built-in `TEST_PROGRAM` bytecode-like harness for invariants and operation sequencing.

## `sources/base-system/e2fsprogs/e2fsck/ehandler.c`
- **Purpose:** I/O error handlers for block reads/writes during fsck.
- **Important symbols/config:** `e2fsck_handle_read_error`, `e2fsck_handle_write_error`, `ehandler_operation`, `ehandler_init`.
- **Dependencies:** io_channel hooks, interactive `ask()`/`preenhalt()`, ext2 block bounds.
- **Integration role:** Central user-interactive recovery policy for media errors.
- **Risks:** Interactive choices can mask persistent media issues; multi-block fallback loops can be slow.
- **Study notes:** Read-path can split multi-block reads into single-block retries for localization.

## `sources/base-system/e2fsprogs/e2fsck/emptydir.c`
- **Purpose:** Intended logic to detect/remove empty directory blocks.
- **Important symbols/config:** `init_empty_dir`, `add_empty_dirblock`, `fix_directory`, `process_empty_dirblock`, `empty_pass1`.
- **Dependencies:** dblist/bitmap APIs and inode/block iteration.
- **Integration role:** Appears auxiliary/experimental cleanup path.
- **Risks:** Snippet shows likely compile/runtime defects (`retval` use before set, `ext2f_get_mem` typo, undeclared `retval` in `process_empty_dirblock`, questionable `&edi` pass); high maintenance risk.
- **Study notes:** Not listed in `OBJS` in provided build files, suggesting currently unbuilt/stale code.

## `sources/base-system/e2fsprogs/e2fsck/encrypted_files.c`
- **Purpose:** Tracks encrypted inode policies across passes and validates policy consistency.
- **Important symbols/config:** `add_encrypted_file`, `find_encryption_policy`, `destroy_encryption_policy_map`, `destroy_encrypted_file_info`; policy IDs incl. `NO_ENCRYPTION_POLICY`, `CORRUPT_ENCRYPTION_POLICY`, `UNRECOGNIZED_ENCRYPTION_POLICY`.
- **Dependencies:** xattr APIs, ext2 rbtree, problem framework (`PR_1_*`).
- **Integration role:** Pass1 gathers inode->policy mapping; pass2 enforces directory/file policy rules.
- **Risks:** Memory growth on huge inode counts; special handling for unknown policy versions intentionally avoids false corruption flags.
- **Study notes:** Uses two-level compression: dedup policies (RB-tree) + run-length inode ranges.

## `sources/base-system/e2fsprogs/e2fsck/extend.c`
- **Purpose:** Small utility to extend a regular file to at least `nblocks`.
- **Important symbols/config:** CLI `filename nblocks blocksize`; seeks to last requested block and performs read/write.
- **Dependencies:** basic POSIX I/O + ext2 memory helper.
- **Integration role:** Developer/test helper, not main fsck path.
- **Risks:** Minimal validation; potential large seek arithmetic issues on some platforms.
- **Study notes:** Uses zeroed temp block and write-back at target offset to force file growth.

## `sources/base-system/e2fsprogs/e2fsck/extents.c`
- **Purpose:** Extent tree analysis, optimization, conversion (blockmap->extent), and replay/rewrite support.
- **Important symbols/config:** `e2fsck_rebuild_extents_later`, `e2fsck_pass1e`, `e2fsck_check_rebuild_extents`, `e2fsck_should_rebuild_extents`, `e2fsck_rewrite_extent_tree`; options `E2F_OPT_CONVERT_BMAP`, `E2F_OPT_NOOPT_EXTENTS`, `E2F_OPT_FIXES_ONLY`.
- **Dependencies:** ext2 extent APIs, bitmap/quota accounting, problem latches/codes, resource tracking.
- **Integration role:** Pass1E optimization phase and shared helper for fast-commit replay extent rewriting.
- **Risks:** Complex block accounting and tree mutations; quota/i_blocks consistency must stay exact.
- **Study notes:** Heuristics avoid repeated pointless rebuilds by accounting for extent-node split behavior.

## `sources/base-system/e2fsprogs/e2fsck/flushb.c`
- **Purpose:** Utility to flush block-device buffer cache (`BLKFLSBUF`).
- **Important symbols/config:** single-arg CLI; Linux ioctl fallback message if unsupported.
- **Dependencies:** POSIX + ioctl/mount headers.
- **Integration role:** Benchmark/testing helper.
- **Risks:** File header warns older kernels could corrupt filesystems; not operationally safe as general tool.
- **Study notes:** Explicitly notes `BLKRRPART` is for partition reread, not this utility.

## `sources/base-system/e2fsprogs/e2fsck/iscan.c`
- **Purpose:** Benchmark-style inode table scan speed test.
- **Important symbols/config:** options `-F` (flush), `-I inode_buffer_blocks`; uses `ext2fs_open_inode_scan` and resource tracking.
- **Dependencies:** ext2fs/blkid/com_err and io stats APIs.
- **Integration role:** Performance diagnostic tool, separate from core e2fsck flow.
- **Risks:** Option parsing appears inconsistent (`"FI"` but uses `optarg` for `-I`), likely bug/typo in snippet.
- **Study notes:** Reports memory, CPU time, and MB/s I/O via generic channel stats.

## `sources/base-system/e2fsprogs/e2fsck/jfs_user.h`
- **Purpose:** Userspace compatibility shim for kernel JBD2 journal code reuse.
- **Important symbols/config:** userspace `buffer_head`, `inode`, `kdev_s`; inline kmalloc/kmem_cache/hash/checksum shims; `J_ASSERT`.
- **Dependencies:** `kernel-jbd.h`, ext2fs CRC, e2fsck context.
- **Integration role:** Enables sharing recovery/revoke logic (`journal.c`, `recovery.c`, `revoke.c`) with minimal divergence.
- **Risks:** Kernel/userspace semantic mismatch; global-context assertion path can hard-abort.
- **Study notes:** Carefully handles pre-C99/inline portability and const-mismatch around `kfree`.

## `sources/base-system/e2fsprogs/e2fsck/journal.c`
- **Purpose:** ext3/ext4 journal validation, replay, fast-commit replay, and journal inode maintenance.
- **Important symbols/config:** `e2fsck_check_ext3_journal`, `e2fsck_run_ext3_journal`, `e2fsck_get_journal`, `e2fsck_journal_load`, `ext4_fc_replay`; checksum helpers and many recovery/problem paths.
- **Dependencies:** JBD2 interfaces, ext2fs inode/block/bitmap APIs, blkid UUID lookup, problem framework, `jfs_user.h`.
- **Integration role:** Pre-pass gatekeeper for journaled filesystems and consistency handoff before full scans.
- **Risks:** Highest complexity area; replay ordering, checksum semantics, and bitmap updates are failure-sensitive.
- **Study notes:** Fast-commit replay keeps temporary extent state and flushes per-inode to reduce tree churn.

## `sources/base-system/e2fsprogs/e2fsck/logfile.c`
- **Purpose:** Builds log filenames from templates and config, opens log/problem log outputs, optional deferred writer process.
- **Important symbols/config:** `%` expansion engine (`%D`, `%T`, `%N`, `%U`, etc.), `set_up_logging`, `save_output`, config keys `log_dir*`, `log_filename`, `problem_log_filename`.
- **Dependencies:** profile config, passwd/hostname/time APIs, process control (`pipe/fork/daemon`).
- **Integration role:** Boot-time and manual-run observability/audit trail.
- **Risks:** Daemonized fallback path and buffering are operationally subtle; global `e2fsck_global_ctx` coupling.
- **Study notes:** Supports relative-log placement with primary/fallback dirs and wait-until-writable behavior.

## `sources/base-system/e2fsprogs/e2fsck/message.c`
- **Purpose:** Message templating/compression layer for diagnostics and prompts.
- **Important symbols/config:** `print_e2fsck_message`, `%` and `@` expansion tables, `expand_*_expression`, `safe_print`, special inode naming.
- **Dependencies:** `problem_context` content, ext2 pathname lookup, locale translation macros.
- **Integration role:** Standardizes user-facing output and problem descriptions across passes.
- **Risks:** Deeply format-driven; malformed templates or context mismatches can produce confusing diagnostics.
- **Study notes:** Supports inode/dirent field introspection (`%I*`, `%D*`) and recursive abbreviation expansion.

## `sources/base-system/e2fsprogs/e2fsck/mtrace.awk`
- **Purpose:** Post-processes `mtrace.c` allocation logs to detect leaks/dup frees/duplicate allocs.
- **Important symbols/config:** Handles record types `+ - < > = !`; tracks `allocated[address]`.
- **Dependencies:** AWK runtime; expected input format from `mtrace` hooks.
- **Integration role:** Developer debugging aid for memory behavior.
- **Risks:** Simplistic model; ignores failed realloc details and may not capture all allocator edge cases.
- **Study notes:** Emits remaining allocated entries at `END` as leak candidates.

## `sources/base-system/e2fsprogs/e2fsck/mtrace.c`
- **Purpose:** GNU malloc-hook-based tracing helpers for allocation debugging.
- **Important symbols/config:** `mtrace()`, hooks `tr_mallochook/tr_reallochook/tr_freehook`, `mallwatch` breakpoint hook.
- **Dependencies:** glibc malloc hook symbols (`__malloc_hook`, etc.), `MALLOC_TRACE` env var.
- **Integration role:** Optional debug instrumentation (paired with `mtrace.awk`).
- **Risks:** Relies on deprecated/removed malloc hooks in modern libc environments; not portable/stable.
- **Study notes:** Includes breakpoint mechanism (`mallwatch` + `tr_break`) for targeted pointer watch debugging.

