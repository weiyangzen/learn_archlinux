# Research: sources/base-system/e2fsprogs/debugfs/extent_inode.c

Source group: `group-001503-607f0da313f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/debugfs/Android.bp`
- **Purpose:** Soong build definition for Android `debugfs` binaries.
- **Important symbols/config:** `debugfs-defaults`, `debugfs_libs`, `cc_binary { name: "debugfs" }`, `cc_binary { name: "debugfs_static" }`, `-DDEBUGFS`, `host_supported: true`.
- **Dependencies:** `e2fsprogs-defaults`; shared/static link against `libext2fs`, `libext2_misc`, `libext2_ss`, `libext2_quota`, etc.
- **Integration role:** Android build-system counterpart to autotools build; packages both dynamic and static executables.
- **Risks:** Source list differs from `Makefile.in` (notably some objects there are absent here), so feature/build skew across platforms is possible.
- **Study notes:** Track parity between Soong and autotools object lists when tracing command availability.

### FILE: `sources/base-system/e2fsprogs/debugfs/Makefile.in`
- **Purpose:** Autotools build/install/test script for `debugfs` and related variants.
- **Important symbols/config:** `DEBUG_OBJS`, `RO_DEBUG_OBJS`, `LIBS`, `STATIC_LIBS`, `LOCAL_CFLAGS=-DDEBUGFS`, generated `debug_cmds.c`/`extent_cmds.c` via `mk_cmds`.
- **Dependencies:** Top-level `MCONFIG`; libss, libext2fs, com_err, blkid, uuid, archive; includes from `../misc` and `../e2fsck`.
- **Integration role:** Canonical non-Android build path producing `debugfs`, `debugfs.static`, `rdebugfs`, manpage, and unit test target `tst_set_fields`.
- **Risks:** Complex per-target compile rules and multiple build modes increase drift risk; read-only vs read-write object sets differ.
- **Study notes:** Generated command-table sources and object lists are the fastest map from command to implementation unit.

### FILE: `sources/base-system/e2fsprogs/debugfs/debug_cmds.ct`
- **Purpose:** Command-table spec for core interactive `debugfs` commands.
- **Important symbols/config:** `command_table debug_cmds;` plus `request do_* ...` entries with aliases (`ls`, `stat`, `extents`, `jo/jw/jr`, etc.).
- **Dependencies:** Processed by `lib/ss/mk_cmds` into C/H request tables used by `ss` command interpreter.
- **Integration role:** Primary routing layer from typed command to handler function.
- **Risks:** Contains many destructive operations (`clri`, `freeb`, `zap`, `set_*`, journal writes) with minimal guardrails beyond runtime checks.
- **Study notes:** This file is the authoritative command inventory and alias map.

### FILE: `sources/base-system/e2fsprogs/debugfs/debugfs.8.in`
- **Purpose:** Manpage template for CLI options, command semantics, environment, and warnings.
- **Important symbols/config:** Template vars `@E2FSPROGS_*@`; documents `-w/-n/-c/-i/-d/-b/-s/-f/-R/-D/-z` and large command catalog.
- **Dependencies:** Substituted during build (`SUBSTITUTE_UPTIME`); behavior references `e2undo`, `e2image`, `e2fsck`, etc.
- **Integration role:** User-facing contract for command behavior and safety expectations.
- **Risks:** Can drift from implementation (especially newer commands/options like journal/fast-commit related behavior).
- **Study notes:** Useful for expected UX; validate discrepancies against `debug_cmds.ct` and handler code.

### FILE: `sources/base-system/e2fsprogs/debugfs/debugfs.c`
- **Purpose:** Main program entry and a large set of core command handlers (open/close/stat/inode/block ops/features/etc.).
- **Important symbols/config:** Global session state `current_fs`, `current_qctx`, `root`, `cwd`; `debugfs_setup_tdb`, `open_filesystem`, `close_filesystem`, `main`; extensive `do_*` handlers.
- **Dependencies:** `libss` command loop, `libext2fs` APIs, e2p feature helpers, journal/MMP structures, pager helpers, inode/block iteration APIs.
- **Integration role:** Central control plane wiring CLI + command interpreter to filesystem mutation/inspection primitives.
- **Risks:** Highly stateful global design; many write-path commands can corrupt FS if misused; undo-file setup failures can hard-exit; undelete path notes known link-count limitations.
- **Study notes:** Follow flow `main -> ss_execute_line -> do_*`; read compile-time guards (`READ_ONLY`, `CONFIG_MMP`, `CONFIG_JBD_DEBUG`) to understand behavior variants.

### FILE: `sources/base-system/e2fsprogs/debugfs/debugfs.h`
- **Purpose:** Shared interface and command-function declarations for debugfs modules.
- **Important symbols/config:** Flags `CHECK_FS_RW`, `CHECK_FS_BITMAPS`, `CHECK_FS_NOTOPEN`; extern global state; prototypes for parsers/helpers and all `do_*` handlers.
- **Dependencies:** `ss/ss.h`, `ext2fs` headers, quota/create-inode interfaces.
- **Integration role:** Contract layer coupling command modules to shared runtime state and utility functions.
- **Risks:** Broad global coupling and many externs make module boundaries weak and side effects easy.
- **Study notes:** Best index for locating which file implements a command.

### FILE: `sources/base-system/e2fsprogs/debugfs/do_journal.c`
- **Purpose:** Implements interactive journal commands (`journal_open/close/write/run`) including synthetic transaction construction.
- **Important symbols/config:** `journal_transaction_t`, flags `J_TRANS_OPEN/J_TRANS_COMMITTED`, helpers `journal_add_blocks_to_trans`, `journal_add_revoke_to_trans`, `journal_commit_trans`, `journal_find_head`.
- **Dependencies:** `journal.h` backend, JBD2 structures/checksum helpers, low-level buffer-head I/O wrappers.
- **Integration role:** High-level command frontend for manipulating/recovering ext3/4 journal content.
- **Risks:** Direct journal writes are inherently dangerous; wrong block lists/file content can produce unrecoverable metadata states; partial error paths rely on caller discipline.
- **Study notes:** Understand transaction lifecycle (open -> add data/revokes -> commit -> close) and checksum/version feature interactions first.

### FILE: `sources/base-system/e2fsprogs/debugfs/do_orphan.c`
- **Purpose:** Implements `orphan_inodes` listing from legacy orphan chain and orphan-file feature.
- **Important symbols/config:** `print_orphan_inode`, `process_orphan_block`, `do_orphan_inodes`, reads `s_last_orphan` and `s_orphan_file_inum`.
- **Dependencies:** inode read helpers, `ext2fs_block_iterate3`, orphan-file layout helpers.
- **Integration role:** Diagnostic visibility into unlinked-but-not-cleaned inode state.
- **Risks:** Corrupted orphan pointers can cause noisy/incomplete traversal; memory handling is simple and not optimized.
- **Study notes:** Distinguish old linked-list orphan tracking (`i_dtime` as next) vs orphan-file block format.

### FILE: `sources/base-system/e2fsprogs/debugfs/dump.c`
- **Purpose:** Implements file extraction commands: `dump`, `cat`, recursive `rdump`.
- **Important symbols/config:** `dump_file`, `fix_perms`, `rdump_inode`, `rdump_symlink`, `do_dump/do_cat/do_rdump`; optional preserve flag `-p`.
- **Dependencies:** ext2 file I/O APIs (`ext2fs_file_open/read/close`), host FS syscalls (`open/chmod/chown/utime/symlink/mkdir`).
- **Integration role:** Bridge from ext filesystem objects to native filesystem outputs.
- **Risks:** Permission/ownership restoration may fail for unprivileged users; recursive dump can be expensive on large trees; only regular/symlink/dir are materialized.
- **Study notes:** `rdump` is traversal + extraction; `dump`/`cat` are thin wrappers around `dump_file`.

### FILE: `sources/base-system/e2fsprogs/debugfs/extent_cmds.ct`
- **Purpose:** Sub-command table for extent-editor mode entered via `extent_open`.
- **Important symbols/config:** `command_table extent_cmds;` with navigation/edit commands (`next`, `up/down`, `insert`, `replace`, `fix_parents`, `set_bmap`, etc.).
- **Dependencies:** Generated into request table and dynamically added/removed by `extent_inode.c`.
- **Integration role:** Secondary REPL namespace specialized for extent-tree manipulation.
- **Risks:** Includes direct structural edits with little safety validation at command layer.
- **Study notes:** Pair with `extent_inode.c` to map each extent subcommand to ext2fs API calls.

### FILE: `sources/base-system/e2fsprogs/debugfs/extent_inode.c`
- **Purpose:** Implements direct extent-tree navigation and mutation commands.
- **Important symbols/config:** Global `current_ino/current_handle`; `do_extent_open/close`; generic navigator `generic_goto_node`; mutators `do_insert_node`, `do_replace_node`, `do_delete_node`, `do_set_bmap`, `do_fix_parents`.
- **Dependencies:** ext2fs extent handle APIs, shared arg-check helpers, ss prompt/request-table APIs.
- **Integration role:** Power-user editing mode for on-disk extent metadata.
- **Risks:** Manual edits can easily create inconsistent trees; handler state is global/session-scoped; prompt/request-table state must stay in sync with handle lifetime.
- **Study notes:** Learn extent cursor semantics (`EXT2_EXTENT_*` ops) before using mutating commands.

### FILE: `sources/base-system/e2fsprogs/debugfs/filefrag.c`
- **Purpose:** Implements `filefrag` command to report contiguous extent counts for files/dirs.
- **Important symbols/config:** Options `-d/-v/-r`; `filefrag_struct`; callbacks `filefrag_blocks_proc`, `filefrag_dir_proc`; report formatting logic.
- **Dependencies:** block iterator, inode read/path resolution helpers, pager, directory iteration.
- **Integration role:** Fragmentation analysis utility inside debugfs (different from external `filefrag` tool path).
- **Risks:** Traversal can be heavy on very large trees; contiguous-range detection is logical/physical adjacency based and may miss higher-level nuances.
- **Study notes:** `-v` reveals per-extent ranges; `-r` builds a manual queue of subdirectories for recursive analysis.

### FILE: `sources/base-system/e2fsprogs/debugfs/htree.c`
- **Purpose:** Implements hash-tree diagnostics: `htree_dump`, `dx_hash`, `dirsearch`.
- **Important symbols/config:** `htree_dump_leaf_node`, `htree_dump_int_node`, checksum-aware parsing, `do_dx_hash` options (`-h/-s/-c/-e/-v`).
- **Dependencies:** ext2 dirhash APIs, directory/block mapping/read helpers, UUID parsing, optional encoding tables.
- **Integration role:** Debug tooling for indexed directories (dx trees), hash behavior, and damaged-index recovery workflows.
- **Risks:** Raw block parsing in corrupted dirs can still mislead despite validity checks; hash settings (casefold/encoding/seed) strongly affect outputs.
- **Study notes:** `dirsearch` is linear data-block scan and useful when index structures are broken.

### FILE: `sources/base-system/e2fsprogs/debugfs/icheck.c`
- **Purpose:** Implements `icheck` (block -> owning inode lookup).
- **Important symbols/config:** `block_info`, `block_walk_struct`, callback `icheck_proc`, inode scan loop with `ext2fs_open_inode_scan/get_next_inode`.
- **Dependencies:** inode scan API, block iterator, inode read semantics, ACL block handling.
- **Integration role:** Reverse-mapping aid for forensic/debug tasks.
- **Risks:** O(inodes × queried-blocks) behavior can be slow; reports first match per queried block, not full sharing graph.
- **Study notes:** Skips deleted/invalid inode cases and aborted scans on table corruption markers.

### FILE: `sources/base-system/e2fsprogs/debugfs/journal.c`
- **Purpose:** Core journal backend and kernel-compat shim used for journal load/check/recovery and I/O emulation.
- **Important symbols/config:** checksum helpers (`ext2fs_journal_sb_csum_*`), buffer-head emulation (`getblk`, `ll_rw_block`, `brelse`), journal open/load/release/recover (`ext2fs_open_journal`, `ext2fs_run_ext3_journal`).
- **Dependencies:** `jfs_user.h`/JBD2 structures, io_channel, blkid UUID device lookup, ext2fs feature/superblock helpers.
- **Integration role:** Foundation used by `do_journal.c` and journal consistency checks in broader e2fsprogs flows.
- **Risks:** Very high-impact code path; feature/endianness/checksum mistakes can corrupt recovery outcomes; external journal discovery adds environment-dependent failure points.
- **Study notes:** Separate concerns: device discovery, superblock validation, revoke/replay lifecycle, and filesystem reopen after replay.

### FILE: `sources/base-system/e2fsprogs/debugfs/journal.h`
- **Purpose:** Public interface for debugfs journal backend.
- **Important symbols/config:** Decls for `ext2fs_open_journal`, `ext2fs_close_journal`, `ext2fs_run_ext3_journal`, checksum block helpers.
- **Dependencies:** `jfs_user.h`.
- **Integration role:** Shared contract between command frontend (`do_journal.c`) and backend (`journal.c`).
- **Risks:** Thin abstraction; callers still need deep knowledge of journal state assumptions.
- **Study notes:** Use as quick map of journal entry points before diving into `journal.c`.

### FILE: `sources/base-system/e2fsprogs/debugfs/logdump.c`
- **Purpose:** Implements `logdump` for parsing and printing journal transactions/blocks (including fast-commit area).
- **Important symbols/config:** Global dump flags (`dump_all`, `dump_old`, etc.), `journal_source` abstraction (internal inode vs external fd), parsers for descriptor/revoke/metadata/FC blocks, `WRAP` macro.
- **Dependencies:** ext2fs file APIs, blkid lookup for external journals, JBD2/fast_commit structs, inode dump helper.
- **Integration role:** Read-only observability tool for journal internals and targeted forensic queries (`-b`, `-i`, `-n`, `-O`, `-S`).
- **Risks:** Complex parser state and wrap logic; corrupted journals can produce partial/ambiguous output; many globals make behavior non-reentrant.
- **Study notes:** Start with `dump_journal()` flow, then `dump_descriptor_block()` and `dump_metadata_block()` for targeted tracing.

