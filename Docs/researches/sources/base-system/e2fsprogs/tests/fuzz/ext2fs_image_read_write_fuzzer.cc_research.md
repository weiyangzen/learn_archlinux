# Research: sources/base-system/e2fsprogs/tests/fuzz/ext2fs_image_read_write_fuzzer.cc

Source group: `group-001825-34cc524de2f6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/fuzz/.gitignore`
- **Purpose:** Ignores locally built fuzzing binaries so test/fuzz builds do not dirty version control.
- **Important symbols/configuration:** Three ignored targets: `ext2fs_check_directory_fuzzer`, `ext2fs_image_read_write_fuzzer`, `ext2fs_read_bitmap_fuzzer`.
- **Dependencies:** Coupled to `Makefile.in` `PROGS` list; drift risk if targets are renamed/added without updating `.gitignore`.
- **Integration role:** Hygiene file for fuzz test workflow; keeps generated executables out of commits.
- **Risks:** Stale ignore list can cause accidental commit noise for new fuzzers.
- **Study notes:** Quick consistency check: compare `.gitignore` entries against `PROGS` after any fuzzer additions.

### `sources/base-system/e2fsprogs/tests/fuzz/Makefile.in`
- **Purpose:** Build recipe for fuzz test binaries in `tests/fuzz`.
- **Important symbols/configuration:**
  - `PROGS` declares three fuzz executables.
  - `SRCS` maps each executable to corresponding `.cc`.
  - `LOCAL_CFLAGS=@fuzzer_cflags@`, `LOCAL_LDFLAGS=@fuzzer_ldflags@` inject fuzzing toolchain flags at configure time.
  - Uses `STATIC_LIBS` for linking (`libsupport`, `libe2p`, `libext2fs`, `libcom_err`) plus `SYSLIBS`.
  - Custom `.cc.o` rule compiles with `$(CXX)` and `$(ALL_CFLAGS)`.
- **Dependencies:** Relies on autoconf substitutions (`@MCONFIG@`, `@FUZZING_CMT@`, `@fuzzer_*@`) and ext2fs/e2p/com_err headers/libraries.
- **Integration role:** Connects libFuzzer-style sources to e2fsprogs internal static libs; ensures reproducible fuzz harness builds under project build system.
- **Risks:** Static-link dependency ordering can be fragile; if configure doesn’t provide fuzz flags, build may produce non-fuzz binaries or fail.
- **Study notes:** `@FUZZING_CMT@all:: $(PROGS)` implies fuzzers may be conditionally enabled by configure macros.

### `sources/base-system/e2fsprogs/tests/fuzz/ext2fs_check_directory_fuzzer.cc`
- **Purpose:** Minimal fuzz harness for `ext2fs_check_directory()` on root inode.
- **Important symbols/configuration:**
  - `LLVMFuzzerTestOneInput` entrypoint.
  - Writes fuzz input to `/tmp/ext2_test_file`.
  - Opens image via `ext2fs_open(..., EXT2_FLAG_IGNORE_CSUM_ERRORS, ..., unix_io_manager, &fs)`.
  - Runs `ext2fs_check_directory(fs, EXT2_ROOT_INO)` then `ext2fs_close(fs)` if open succeeds.
- **Dependencies:** POSIX file APIs (`open/write/close`), `ext2fs/ext2fs.h`, ext2fs library runtime.
- **Integration role:** Targets directory-validation code paths with malformed filesystem images.
- **Risks:** No checks for `open`/`write` failure; fixed `/tmp` filename is collision-prone in parallel fuzzing; disk-backed temp file can be slower than memfd.
- **Study notes:** This harness is intentionally simple and deterministic but less isolated than memfd-based harnesses in sibling files.

### `sources/base-system/e2fsprogs/tests/fuzz/ext2fs_image_read_write_fuzzer.cc`
- **Purpose:** Fuzzes ext2 image bitmap/inode/super read and write APIs through multiple operation modes.
- **Important symbols/configuration:**
  - `FuzzedDataProvider` splits input into `FuzzerType`, `flags`, remaining bytes.
  - `FuzzerType` enum selects one of six operations (`ext2fs_image_*_{read,write}`).
  - Uses `memfd_create` by default (`SAVE_FS_IMAGE` toggles to disk file).
  - Optional debug macros: `USE_FLAGS`, `DUMP_SUPER`, `SAVE_FS_IMAGE`.
  - Registers/unregisters ext2 error table (`add_error_table`, `remove_error_table`).
- **Dependencies:** libFuzzer helper `fuzzer/FuzzedDataProvider.h`, Linux `memfd` syscall, ext2fs APIs, e2p/support printing helpers, com_err.
- **Integration role:** Broad exercise of image serialization/deserialization paths with corrupted/structured inputs and optional flag perturbation.
- **Risks:** Linux-specific due to `SYS_memfd_create` and `/proc/self/fd`; frequent `printf/com_err` may reduce fuzz throughput; flag fuzzing is disabled unless `USE_FLAGS` is defined.
- **Study notes:** `flags` consumed from input but forced to `0` by default, so corpus mainly explores image content, not open-flag state space.

### `sources/base-system/e2fsprogs/tests/fuzz/ext2fs_read_bitmap_fuzzer.cc`
- **Purpose:** Fuzzes bitmap-reading paths (`ext2fs_read_block_bitmap`, `ext2fs_read_inode_bitmap`) after opening a fuzzed filesystem image.
- **Important symbols/configuration:**
  - `FuzzedDataProvider` chooses `FuzzerType` (block vs inode bitmap) and optional `flags`.
  - Same memfd/disk toggle and debug macro pattern as image read/write fuzzer.
  - Opens fs with `EXT2_FLAG_IGNORE_CSUM_ERRORS`; closes with error check (`retval = ext2fs_close(fs)`).
- **Dependencies:** Same stack as previous file: libFuzzer provider, Linux memfd syscall, ext2fs/e2p/com_err/support libs.
- **Integration role:** Focused harness for bitmap parser/loader logic, isolating two common metadata paths.
- **Risks:** Linux/procfs assumptions reduce portability; disabled flag fuzzing unless compiled with `USE_FLAGS`; `printf/com_err` noise can impact performance.
- **Study notes:** Slightly stricter resource/error handling than `ext2fs_check_directory_fuzzer.cc` (close errors reported).

