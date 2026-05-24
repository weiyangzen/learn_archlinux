# Research: sources/base-system/e2fsprogs/lib/ext2fs/tst_bitmaps_cmd.ct

Source group: `group-001536-d47b7d5c1ca0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/lib/ext2fs/tdb.c`
- **Purpose:** Monolithic in-tree copy of Samba TDB core (hash DB) implementing open/close, locking, I/O, freelist management, traversal, transactions, recovery, debug dump, and error mapping.
- **Important symbols/config:** `struct tdb_context`, `struct list_struct`, `struct tdb_header`; flags like `TDB_INTERNAL`, `TDB_NOMMAP`, `TDB_NOLOCK`, `TDB_NOSYNC`, `TDB_SEQNUM`; magic values (`TDB_MAGIC`, `TDB_FREE_MAGIC`, `TDB_DEAD_MAGIC`, `TDB_RECOVERY_MAGIC`); lock offsets `GLOBAL_LOCK/ACTIVE_LOCK/TRANSACTION_LOCK`.
- **Dependencies:** POSIX file APIs (`open/pread/pwrite/ftruncate/fcntl`), optional `mmap/msync/utime`, `tdb.h`, libc alloc/string/time.
- **Integration role:** Persistence backend used by ext2fs features needing lightweight key/value storage and journaling-like undo/recovery behavior; exposes public APIs declared in `tdb.h`.
- **Risks:** Complex lock layering (chain/global/transaction/record) can deadlock if caller order is wrong; transaction correctness depends on fsync/msync semantics; many integer/offset operations are 32-bit (`tdb_off_t`, `tdb_len_t`) so large-file limits/overflow risk; mixed mmap and pwrite consistency relies on platform assumptions.
- **Study notes:** Read in this order: open/lock/I/O methods table, freelist allocate/free, store/delete path, then transaction commit/recover path.

### `sources/base-system/e2fsprogs/lib/ext2fs/tdb.h`
- **Purpose:** Public API and constants for TDB, plus ext2fs-specific symbol renaming.
- **Important symbols/config:** Store modes (`TDB_INSERT/REPLACE/MODIFY`), open flags, `enum TDB_ERROR`, `TDB_DATA`, callback typedefs, logging context, full API prototypes.
- **Dependencies:** Standard types (`size_t`, `mode_t`), compiler `PRINTF_ATTRIBUTE`.
- **Integration role:** ABI contract between ext2fs code and embedded TDB implementation; macro renames (`tdb_* -> ext2fs_tdb_*`) avoid symbol collisions with system Samba TDB.
- **Risks:** Header/API mirrors older TDB behavior; callers must respect locking/parser constraints not expressible in types.
- **Study notes:** Renaming block is critical for understanding linker behavior in e2fsprogs builds.

### `sources/base-system/e2fsprogs/lib/ext2fs/tdbtool.c`
- **Purpose:** Interactive CLI utility for creating/opening and inspecting/modifying TDB files.
- **Important symbols/config:** Command table (`create/open/dump/store/show/delete/list/free/info/first/next`), escaped-input converter, traversal-based operations.
- **Dependencies:** `tdb.h`, stdio/stdlib/string, shell `system()` for `!` command.
- **Integration role:** Developer/operator debugging tool for TDB content, not core library path.
- **Risks:** Minimal validation; command parsing is simplistic; `system(arg1)` can execute arbitrary shell input; non-binary-safe display for arbitrary data.
- **Study notes:** Useful reference for practical API usage patterns (`tdb_fetch/store/traverse/firstkey/nextkey`).

### `sources/base-system/e2fsprogs/lib/ext2fs/test_io.c`
- **Purpose:** Test I/O manager wrapper for ext2fs `io_channel`, adding logging, callbacks, fault injection, block dumps, and abort-on-access triggers.
- **Important symbols/config:** `struct test_private_data`; env controls `TEST_IO_LOGFILE`, `TEST_IO_FLAGS`, `TEST_IO_BLOCK`, `TEST_IO_READ_ABORT`, `TEST_IO_WRITE_ABORT`; `test_io_manager`.
- **Dependencies:** ext2fs I/O manager API, callback globals (`test_io_cb_*`), stdio/env parsing.
- **Integration role:** Harness layer used by multiple tests to observe and perturb low-level block I/O.
- **Risks:** Global callback state is process-global (not thread-isolated); abort paths intentionally hard-stop process.
- **Study notes:** Good model for composing custom `io_manager` implementations in ext2fs.

### `sources/base-system/e2fsprogs/lib/ext2fs/tst_badblocks.c`
- **Purpose:** Unit/regression test for badblocks list APIs (add/del/test/iterate/equality/file I/O).
- **Important symbols/config:** Test vectors `test1..test5a`; helpers for list creation, validation, mutation sequences, serialization roundtrip.
- **Dependencies:** `ext2fs_badblocks_*`, `ext2fs_read_bb_FILE*`, `ext2fs_write_bb_FILE`, temporary `ext2_filsys`.
- **Integration role:** Verifies correctness of bad block tracking logic used by fs tools.
- **Risks:** Manual fs mock setup in invalid-input test is brittle if ext2_filsys layout/contracts change.
- **Study notes:** Covers both normal ordering/duplicate handling and invalid block callback behavior.

### `sources/base-system/e2fsprogs/lib/ext2fs/tst_bitmaps.c`
- **Purpose:** Interactive/scriptable test shell for inode/block bitmap operations and search helpers.
- **Important symbols/config:** `setup` command chooses bitmap backend/type and 64-bit vs legacy mode; commands for set/clear/test/find-first-{set,zero}/dump.
- **Dependencies:** ext2fs bitmap APIs, `ss` command subsystem, `test_io_manager`.
- **Integration role:** Exerciser for bitmap backend semantics and range edge cases.
- **Risks:** Relies on command scripts for assertions (not strict unit-test framework); portability hacks around `getopt` reset are easy to regress.
- **Study notes:** Pairs with `.ct`, `.cmds`, `.exp` files to form reproducible golden-output tests.

### `sources/base-system/e2fsprogs/lib/ext2fs/tst_bitmaps_cmd.ct`
- **Purpose:** `ss` command-table definition mapping textual commands to functions in `tst_bitmaps.c`.
- **Important symbols/config:** Request aliases (`setb`, `ffzb`, `dump_bb`, etc.).
- **Dependencies:** `ss` code generation/runtime.
- **Integration role:** Declares command grammar for bitmap test REPL/script execution.
- **Risks:** Drift between command names here and handlers breaks scripted tests.
- **Study notes:** Treat as interface spec for `tst_bitmaps_cmds` script files.

### `sources/base-system/e2fsprogs/lib/ext2fs/tst_bitmaps_cmds`
- **Purpose:** Scripted command sequence driving `tst_bitmaps` behavior across many edge cases.
- **Important symbols/config:** Mix of range operations, invalid ranges, and search calls.
- **Dependencies:** `tst_bitmaps` command parser and `.ct` table.
- **Integration role:** Deterministic test input for golden comparison.
- **Risks:** Hardcoded assumptions on output formatting and error strings.
- **Study notes:** Read alongside `tst_bitmaps_exp` to understand intended semantics.

### `sources/base-system/e2fsprogs/lib/ext2fs/tst_bitmaps_exp`
- **Purpose:** Expected stdout transcript for `tst_bitmaps_cmds`.
- **Important symbols/config:** Encodes expected success/failure/error-message behavior for many API calls.
- **Dependencies:** Exact wording from ext2fs error messages and test tool prints.
- **Integration role:** Golden-file oracle for regression tests.
- **Risks:** Sensitive to message text changes and localization.
- **Study notes:** Useful quick map of edge-case return conventions (e.g., invalid args vs not found).

### `sources/base-system/e2fsprogs/lib/ext2fs/tst_bitops.c`
- **Purpose:** Functional tests for bit operation primitives (32-bit and 64-bit variants, including large bit indices).
- **Important symbols/config:** `bitarray`, `bits_list`, `BIG_TEST_BIT`; checks `test/set/clear/fast_*` APIs.
- **Dependencies:** ext2fs bitops APIs, large heap allocation for big-index test.
- **Integration role:** Guards low-level bit manipulation correctness used throughout bitmap code.
- **Risks:** Large allocation (`1<<29`) may fail on constrained test environments.
- **Study notes:** Confirms semantic parity between normal and “fast” bitops variants.

### `sources/base-system/e2fsprogs/lib/ext2fs/tst_byteswap.c`
- **Purpose:** Validates endian swap helpers `ext2fs_swab16` and `ext2fs_swab32`.
- **Important symbols/config:** Paired known-value vectors `test1`, `test2`.
- **Dependencies:** ext2fs byteswap helpers.
- **Integration role:** Sanity check for endianness-critical metadata conversions.
- **Risks:** Narrow scope (does not cover 64-bit or structure-level swaps).
- **Study notes:** Simple but high-signal regression for portability.

### `sources/base-system/e2fsprogs/lib/ext2fs/tst_cmds.ct`
- **Purpose:** Minimal `ss` command-table for libext2fs debug test commands.
- **Important symbols/config:** Registers `block_iterate` request.
- **Dependencies:** `ss` framework and `tst_libext2fs.c`.
- **Integration role:** Extends debugfs-like shell with test command hook.
- **Risks:** Very small surface; mostly maintenance coupling to handler name.
- **Study notes:** Demonstrates how custom commands are injected into the `ss` subsystem.

### `sources/base-system/e2fsprogs/lib/ext2fs/tst_fs_struct.c`
- **Purpose:** Prints/checks field offsets/sizes for `struct_ext2_filsys` to detect ABI/layout drift.
- **Important symbols/config:** `check_field` macro + ordered field list.
- **Dependencies:** compiler `offsetof` support and `ext2fs.h`.
- **Integration role:** Build/test-time structure layout verification for compatibility-sensitive code.
- **Risks:** Tied to compiler/version/packing assumptions.
- **Study notes:** Useful when changing `ext2_filsys` internals or diagnosing binary compatibility issues.

### `sources/base-system/e2fsprogs/lib/ext2fs/tst_getsectsize.c`
- **Purpose:** CLI test for device logical/physical sector size and direct-I/O alignment queries.
- **Important symbols/config:** `ext2fs_get_device_sectsize`, `ext2fs_get_device_phys_sectsize`, `ext2fs_get_dio_alignment`.
- **Dependencies:** device path access, ext2fs device helpers, `open()`.
- **Integration role:** Diagnostic utility for block-device capability probing.
- **Risks:** Device-specific behavior and permissions can vary widely.
- **Study notes:** Helps explain failures related to alignment-sensitive I/O modes.

### `sources/base-system/e2fsprogs/lib/ext2fs/tst_getsize.c`
- **Purpose:** CLI test for block device size retrieval in 1K blocks.
- **Important symbols/config:** `ext2fs_get_device_size2`.
- **Dependencies:** ext2 error tables + device access.
- **Integration role:** Sanity check utility for size-detection code path used by mkfs/fsck.
- **Risks:** Output text typo (“is device has”) is harmless but indicates low polish.
- **Study notes:** Small wrapper; behavior mostly in ext2fs core function.

### `sources/base-system/e2fsprogs/lib/ext2fs/tst_inode_size.c`
- **Purpose:** Verifies field sizes/offsets of `struct ext2_inode_large` and small-inode boundary at 128 bytes.
- **Important symbols/config:** `check_field` calls for core and extra inode fields.
- **Dependencies:** `ext2_fs.h`, compile-time struct layout.
- **Integration role:** ABI/layout guardrail for on-disk inode compatibility.
- **Risks:** Must be updated as inode format evolves.
- **Study notes:** Good checklist for auditing inode feature additions.

### `sources/base-system/e2fsprogs/lib/ext2fs/tst_iscan.c`
- **Purpose:** Tests inode table scanning behavior in presence of bad blocks, via instrumented test I/O callbacks.
- **Important symbols/config:** Bad block vector `test_vec`; touched/bad bitmap tracking; handling `EXT2_ET_BAD_BLOCK_IN_INODE_TABLE`.
- **Dependencies:** `test_io_manager`, inode scan APIs, bitmap/badblocks APIs.
- **Integration role:** Validates resilient scanning and correct bad-inode reporting.
- **Risks:** Assumes specific scan/read patterns and grouping behavior.
- **Study notes:** Demonstrates coupling between I/O errors and inode-scan recovery semantics.

### `sources/base-system/e2fsprogs/lib/ext2fs/tst_libext2fs.c`
- **Purpose:** Test harness that embeds extra commands into debugfs context, currently for block iteration output.
- **Important symbols/config:** `extra_cmds = &libext2fs_cmds`; `do_block_iterate` with `BLOCK_FLAG_READ_ONLY`.
- **Dependencies:** debugfs internals (`current_fs`, argument helpers), ext2fs block iterator v3, `ss`.
- **Integration role:** Manual/interactive inspection tool for extent/block mapping behavior.
- **Risks:** Depends on debugfs-private APIs; fragile to debugfs refactors.
- **Study notes:** Practical example of block iterator callback usage.

### `sources/base-system/e2fsprogs/lib/ext2fs/tst_super_size.c`
- **Purpose:** Verifies ext2 superblock (`ext2_super_block`) exact field offsets/sizes and total 1024-byte layout.
- **Important symbols/config:** exhaustive `check_field` list including modern fields (encryption, checksums, orphan file).
- **Dependencies:** `ext2_fs.h`, compiler `offsetof`.
- **Integration role:** Critical on-disk format regression guard.
- **Risks:** Requires synchronized updates whenever superblock definition changes.
- **Study notes:** Fast way to audit compatibility impact of superblock edits.

### `sources/base-system/e2fsprogs/lib/ext2fs/tst_types.c`
- **Purpose:** Ensures fixed-width ext2 types (`__u8/__u16/...`) have expected sizes on target toolchain.
- **Important symbols/config:** size assertions for signed/unsigned 8/16/32/64-bit types.
- **Dependencies:** `ext2fs/ext2_types.h`.
- **Integration role:** Basic portability gate for all on-disk structure correctness.
- **Risks:** Minimal; mainly catches toolchain/platform misconfiguration.
- **Study notes:** Foundational sanity test for cross-platform builds.

### `sources/base-system/e2fsprogs/lib/ext2fs/undo_io.c`
- **Purpose:** I/O manager that records pre-image data for overwritten filesystem blocks into an e2undo file, enabling rollback.
- **Important symbols/config:** `struct undo_header`, `undo_key`, `undo_key_block`; magic `E2UNDO02` and `KEYBLOCK_MAGIC`; feature flags (`E2UNDO_FEATURE_COMPAT_FS_OFFSET`); tunable `tdb_data_size`; state flag `E2UNDO_STATE_FINISHED`.
- **Dependencies:** ext2fs `io_channel` stack, bitmap APIs, CRC32C helpers, exit hooks, backing I/O manager, file/device APIs.
- **Integration role:** Transparent wrapper around real device I/O for tools that support undo/rollback semantics (captures old blocks before write/discard/zeroout/write_byte).
- **Risks:** Recovery integrity depends on correct key/index flushing order and CRCs; reopen/resume path is complex and corruption-sensitive; global/static config (`tdb_file`, backing manager) is not thread-safe; extent coalescing and size math are subtle.
- **Study notes:** Key control flow is `undo_write_* -> undo_write_tdb -> write_undo_indexes`; reopen logic (`try_reopen_undo_file`) is central for multi-step upgrade workflows.

