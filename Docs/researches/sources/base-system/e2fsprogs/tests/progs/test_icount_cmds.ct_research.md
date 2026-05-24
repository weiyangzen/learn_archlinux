# Research: sources/base-system/e2fsprogs/tests/progs/test_icount_cmds.ct

Source group: `group-001900-00ee4b12f188`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/e2fsprogs/tests/progs/Makefile.in`
- Purpose: Build test utilities under `tests/progs`, especially `test_icount`, `test_rel`, and `crcsum`, and generate command parser C sources from `.ct` files.
- Important symbols/config:
  - `MK_CMDS`: points to `../../lib/ss/mk_cmds` with `_SS_DIR_OVERRIDE` for command table generation.
  - `PROGS`: `test_icount crcsum` (note: `test_rel` is built by explicit target but omitted from `PROGS`).
  - `LIBS/DEPLIBS`: links against ext2fs, ss, com_err, and system libs.
  - Pattern rule `.c.o` runs compile plus `CHECK_CMD` and `CPPCHECK_CMD`.
- Dependencies: build-time dependency on `lib/ss/mk_cmds`, libext2fs, libss, libcom_err, generated headers from top build tree.
- Integration role: bridges test command table specs (`*.ct`) with compiled REPL-style test programs used to exercise ext2fs internals.
- Risks:
  - `test_rel` not in `PROGS` may make `clean`/`all` behavior inconsistent versus intent.
  - `hold_inode.c` and `random_exercise.c` are present in directory but not built here.
- Study notes: inspect generated `test_*_cmds.c` to understand how `ss` command dispatch maps onto handlers.

## `sources/base-system/e2fsprogs/tests/progs/crcsum.c`
- Purpose: Minimal CLI that computes CRC32C over stdin or one file.
- Important symbols/config:
  - `csum_func = ext2fs_crc32c_le`.
  - Initial CRC state `~0` (all bits set).
  - `-h` handled via `getopt`; any option prints usage through `com_err`.
- Dependencies: `ext2fs/ext2fs.h` for checksum routine, `com_err` for error reporting, libc file I/O.
- Integration role: quick checksum helper used in test workflows where ext2fs CRC behavior needs command-line probing.
- Risks:
  - Uses `while (!feof(f))` pattern; can be subtle (extra loop pass), though guarded by `cnt`.
  - Prints raw unsigned decimal only; no hex formatting option.
- Study notes: compare output expectations with ext2 metadata checksum conventions (seed/finalization choices matter).

## `sources/base-system/e2fsprogs/tests/progs/hold_inode.c`
- Purpose: Open a file or directory and keep descriptor alive for 30 seconds.
- Important symbols/config:
  - Takes exactly one path argument.
  - Uses `stat` to branch: `opendir` for dir, `open(O_RDONLY)` for file.
  - `sleep(30)` keeps inode pinned/open.
- Dependencies: POSIX stat/open/dir APIs.
- Integration role: stress/behavior helper for filesystem tests around in-use inode/dentry behavior.
- Risks:
  - Old-style `main` declaration without explicit return type.
  - Missing `<stdlib.h>` include despite `exit()` use.
  - No descriptor/DIR cleanup before process exit (acceptable for short-lived tool).
- Study notes: useful when paired with unlink/rename tests to observe orphan/in-use semantics.

## `sources/base-system/e2fsprogs/tests/progs/random_exercise.c`
- Purpose: Randomly create/truncate/unlink/close files and dirs to stress ext2/ext3 orphan handling and journaling churn.
- Important symbols/config:
  - `MAXFDS=128`, `STATE_*` lifecycle in `state_array`.
  - `DATA_SIZE=65536` buffer, random truncation/write sizes.
  - Loop runs `100000` operations.
- Dependencies: POSIX file APIs; libc RNG (`random`, `mktemp`, `strcpy`, etc.).
- Integration role: workload generator for racey/high-churn filesystem behavior under open-unlinked file patterns.
- Risks:
  - `mktemp` is insecure/obsolete and race-prone.
  - Potential out-of-bounds on `state_array[fd]` if `open()` returns fd >= `MAXFDS`.
  - Duplicate assignment before `fd < 0` check (`state_array[fd].isdir = isdir`) can index with negative fd.
  - Old-style `main`, unchecked return values for several syscalls.
- Study notes: this is intentionally rough stress code; reliability issues are part of what to account for before modern CI use.

## `sources/base-system/e2fsprogs/tests/progs/test_icount.c`
- Purpose: Interactive/scriptable harness for ext2 inode count (`icount`) APIs.
- Important symbols/config:
  - Globals: `ext2_filsys test_fs`, `ext2_icount_t test_icount`.
  - Command handlers: create/free/fetch/inc/dec/store/dump/validate/get_size.
  - Uses `ss` subsystem (`ss_create_invocation`, `ss_execute_line`, `ss_listen`).
  - Initializes synthetic fs via `ext2fs_initialize("/dev/null", ...)` with fixed superblock sizing.
  - CLI modes: `-R <request>` one-shot command; `-f <cmd_file>` scripted batch.
- Dependencies: libext2fs (`icount` API, fs init), libss command framework, libcom_err.
- Integration role: primary regression/debug shell for inode count bookkeeping behavior in ext2fs library.
- Risks:
  - Relies on global mutable state and command ordering; misuse leads to null-state errors.
  - Fixed synthetic fs geometry may hide edge cases beyond `s_inodes_count=20000`.
  - `while (!feof(f))` in script loader pattern (common but non-ideal).
- Study notes: map each `do_*` handler to corresponding `ext2fs_icount_*` call to understand API contract and failure modes.

## `sources/base-system/e2fsprogs/tests/progs/test_icount.h`
- Purpose: Declarations for `test_icount` command handlers used by generated command table glue.
- Important symbols/config: prototypes for all `do_*` icount operations.
- Dependencies: expects `ss_argv_t` type from `ss/ss.h`.
- Integration role: shared compile-time contract between handwritten handler file and generated `test_icount_cmds.c`.
- Risks: no include guards in snippet shown (could rely on single inclusion discipline).
- Study notes: keep function signatures aligned with `ss` callback expectations to avoid ABI mismatches.

## `sources/base-system/e2fsprogs/tests/progs/test_icount_cmds.ct`
- Purpose: Declarative command table defining `test_icount` REPL commands and aliases.
- Important symbols/config:
  - `command_table test_cmds;`
  - Requests map user commands (e.g., `create`, `inc`, `check`) to `do_*` functions.
- Dependencies: processed by `mk_cmds` to generate C dispatch code.
- Integration role: command UX layer for invoking icount test handlers interactively or from scripts.
- Risks: alias drift or missing command entries can silently reduce test coverage of handlers.
- Study notes: this file is the authoritative command surface; generated C should not be edited directly.

## `sources/base-system/e2fsprogs/tests/progs/test_rel.c`
- Purpose: Interactive/scriptable harness for block relocation (`brel`) and inode relocation (`irel`) table APIs.
- Important symbols/config:
  - Globals: `ext2_irel irel`, `ext2_brel brel`.
  - Parser helpers: `parse_inode`, `parse_block`; guard helpers `check_brel`, `check_irel`.
  - Full CRUD/iteration/move commands for both tables, plus inode reference iteration APIs.
  - Script mode via `source_file`; one-shot command via `-R`; REPL via `ss_listen`.
- Dependencies: libext2fs relocation APIs (`irel.h`, `brel.h`), libss, libcom_err.
- Integration role: focused exerciser for relocation metadata operations used by filesystem resizing/relocation logic.
- Risks:
  - `do_brel_move` checks `argc < 2` but uses `argv[2]`; should require at least 3 args.
  - `source_file` does not close `f` when not stdin (fd leak in batch mode).
  - Uses old-style `void main`.
- Study notes: inspect behavior of `*_start_iter`/`*_next` and `*_start_iter_ref`/`*_next_ref` pairs; iterator contracts are central.

## `sources/base-system/e2fsprogs/tests/progs/test_rel.h`
- Purpose: Prototypes for all relocation-table command handlers.
- Important symbols/config: declarations for `brel_*` and `irel_*` command functions.
- Dependencies: `ss_argv_t` from `ss` framework.
- Integration role: interface contract between generated command table glue and handler implementations.
- Risks: no include guards shown; relies on controlled inclusion.
- Study notes: useful checklist to verify command coverage versus `.ct` mapping.

## `sources/base-system/e2fsprogs/tests/progs/test_rel_cmds.ct`
- Purpose: Declarative command table for `test_rel` command interpreter, covering both block and inode relocation operations.
- Important symbols/config:
  - `command_table test_cmds;`
  - Rich aliases (`bput`, `igetorig`, `istartr`, etc.) for operator convenience.
- Dependencies: consumed by `mk_cmds` during build to produce `test_rel_cmds.c`.
- Integration role: user-facing command routing for relocation test harness in REPL and script modes.
- Risks: textual command definitions are easy to desync from handler semantics if handler signatures/usage change.
- Study notes: command aliases indicate expected interactive workflows; good starting point for scripted regression scenarios.

