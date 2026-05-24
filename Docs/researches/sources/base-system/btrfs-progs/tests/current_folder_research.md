# Folder Research: sources/base-system/btrfs-progs/tests

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 28
- Recursive files: 461
- Direct child folders: 7

## Direct Child Folders

- `sources/base-system/btrfs-progs/tests/cli-tests`
- `sources/base-system/btrfs-progs/tests/convert-tests`
- `sources/base-system/btrfs-progs/tests/fsck-tests`
- `sources/base-system/btrfs-progs/tests/fuzz-tests`
- `sources/base-system/btrfs-progs/tests/misc-tests`
- `sources/base-system/btrfs-progs/tests/mkfs-tests`
- `sources/base-system/btrfs-progs/tests/template`

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/Makefile`

- Status: `OK`
- Top-level test orchestration Makefile for `btrfs-progs/tests`, mapping `make` targets to category runner scripts.
- - `test` target runs: `test-check`, `test-check-lowmem`, `test-mkfs`, `test-misc`, `test-cli`, `test-fuzz`.

### `sources/base-system/btrfs-progs/tests/README.md`

- Status: `OK`
- Primary test framework documentation for btrfs-progs test architecture, runtime requirements, conventions, and authoring guidance.
- - Core selection vars: `TEST`, `TEST_FROM`.

### `sources/base-system/btrfs-progs/tests/array-test.c`

- Status: `OK`
- Small C test binary for `common/array.h` dynamic array helpers.
- - Test cases:

### `sources/base-system/btrfs-progs/tests/btree-test.c`

- Status: `OK`
- Low-level B-tree mutation/search stress test against a btrfs image using kernel-shared ctree APIs.
- - Fixed parameters: `run_size=300000`, `max_key=100000000`.

### `sources/base-system/btrfs-progs/tests/build-tests.sh`

- Status: `OK`
- Build-matrix script validating multiple configure options, crypto backends, targets, and sanitizer/debug build modes.
- - Optional first arg `--ccache` enables a local `.ccache` path.

### `sources/base-system/btrfs-progs/tests/check-setup.sh`

- Status: `OK`
- Quick prerequisite scanner across `*-tests` directories by grepping `check_global_prereq` usage inside test scripts.
- - Iterates test dirs and extracts tokens from lines containing `check_global_prereq`.

### `sources/base-system/btrfs-progs/tests/clean-tests.sh`

- Status: `OK`
- Manual cleanup utility for leftover mounts, loop devices, and generated artifacts after failed/incomplete test runs.
- - Resolves repo/internal binaries similarly to other runners (`TOP`, `TEST_TOP`, `INTERNAL_BIN`).

### `sources/base-system/btrfs-progs/tests/cli-tests.sh`

- Status: `OK`
- Driver for CLI coverage tests under `tests/cli-tests/*`, executing each case's `test.sh`.
- - Environment bootstrap: computes `TOP`, `TEST_TOP`, `RESULTS`, exports context vars.

### `sources/base-system/btrfs-progs/tests/common`

- Status: `OK`
- Central shared shell library for all test categories: command wrappers, environment setup, privilege handling, image/device helpers, dataset generation, and result validation.
- - Execution wrappers: `run_check`, `run_check_stdout`, `run_mayfail*`, `run_mustfail*`.

### `sources/base-system/btrfs-progs/tests/common.convert`

- Status: `OK`
- Shared helper library specific to conversion tests (ext*/reiserfs/ntfs to btrfs), including dataset population, checksum/metadata parity checks, conversion execution, and rollback validation.
- - Prep/mount helpers: `run_check_mount_convert_dev`, `convert_test_prep_fs`.

### `sources/base-system/btrfs-progs/tests/common.local`

- Status: `OK`
- Local override policy for injecting extra command arguments into tests, primarily low-memory `btrfs check` behavior.
- - Defaults `TEST_ENABLE_OVERRIDE=false` unless pre-set.

### `sources/base-system/btrfs-progs/tests/convert-tests.sh`

- Status: `OK`
- Runner for `convert-tests/*` directories, executing each custom `test.sh` conversion case.
- - Bootstraps test environment and sources both `common` and `common.convert`.

### `sources/base-system/btrfs-progs/tests/export-testsuite.sh`

- Status: `OK`
- Builds a standalone testsuite tarball (`btrfs-progs-tests.tar.gz`) from controlled file lists.
- - Requires `testsuite-files` spec with record types:

### `sources/base-system/btrfs-progs/tests/fsck-tests.sh`

- Status: `OK`
- Runner for fsck-focused regression tests over crafted images and custom scripts under `fsck-tests/*`.
- - Preconditions: `btrfs-corrupt-block`, `btrfs-image`, `btrfs`, `btrfstune`, kernel support.

### `sources/base-system/btrfs-progs/tests/fsstress.c`

- Status: `OK`
- Large filesystem stress generator (adapted from fstests/ltp) that runs randomized metadata/data operations across multiple processes, with optional AIO/io_uring and Btrfs subvolume operations.
- - Operation enum `opty_t` and descriptor table `ops[]` define frequencies, write/read classification, and function dispatch.

### `sources/base-system/btrfs-progs/tests/fssum.c`

- Status: `OK`
- Filesystem tree checksum/manifest utility that hashes metadata, data, xattrs, and optional sparse-layout structure for comparison/verification workflows.
- - SHA-256 based accumulator type `sum_t` and helpers (`sum_add_*`, `sum_to_string`).

### `sources/base-system/btrfs-progs/tests/fuzz-tests.sh`

- Status: `OK`
- Runner for fuzz/crafted-image scenario scripts in `fuzz-tests/*`.
- - Environment initialization mirrors other category runners.

### `sources/base-system/btrfs-progs/tests/hash-tests.sh`

- Status: `OK`
- Build-and-run hash vector test (`hash-vectest`) across all supported crypto backends.
- - Rebuilds from clean state per backend.

### `sources/base-system/btrfs-progs/tests/ioctl-test.c`

- Status: `OK`
- Compile/runtime verifier for btrfs ioctl number definitions and ABI layout assumptions.
- - Macro lists (`LIST_BASE`, `LIST_32_COMPAT`, `LIST_64_COMPAT`) enumerate tested ioctls.

### `sources/base-system/btrfs-progs/tests/json-formatter-test.c`

- Status: `OK`
- Unit-style test driver for JSON output formatting APIs.
- - Initializes command config with `btrfs_config_init(); bconf.output_format = CMD_FORMAT_JSON;`.

### `sources/base-system/btrfs-progs/tests/library-test.c`

- Status: `OK`
- Link/API compatibility check for external-style libbtrfs includes and selected library entry points.
- - Dual include mode:

### `sources/base-system/btrfs-progs/tests/misc-tests.sh`

- Status: `OK`
- Runner for heterogeneous functional cases under `misc-tests/*`.
- - Preconditions include several internal tools: `btrfs-corrupt-block`, `btrfs-image`, `btrfstune`, `btrfs-find-root`, `btrfs-select-super`, `btrfs`.

### `sources/base-system/btrfs-progs/tests/mkfs-tests.sh`

- Status: `OK`
- Runner for mkfs-focused test cases under `mkfs-tests/*`.
- - Preconditions: `mkfs.btrfs`, `btrfs`, kernel btrfs support.

### `sources/base-system/btrfs-progs/tests/nullb`

- Status: `OK`
- Utility script to manage `null_blk` configfs devices for zoned-device testing.
- - Commands: `setup`, `create [-s size] [-z zonesize]`, `ls|list`, `rm|delete NAME`.

### `sources/base-system/btrfs-progs/tests/scan-results.sh`

- Status: `OK`
- Post-run log scanner for common failure signatures in test result text files.
- - `scan_log()` tracks last `=== START TEST` marker and flags matching patterns:

### `sources/base-system/btrfs-progs/tests/string-table-test.c`

- Status: `OK`
- Small unit-style exerciser for `common/string-table` rendering helpers.
- - Test cases:

### `sources/base-system/btrfs-progs/tests/test-console.sh`

- Status: `OK`
- Interactive command loop with test environment preloaded and command/output logging to `tests/test-console.txt`.
- - Sets `TOP`, `TEST_TOP`, `IMAGE`, `RESULTS`, sources `common` and `common.convert`.

### `sources/base-system/btrfs-progs/tests/testsuite-files`

- Status: `OK`
- Manifest spec consumed by `export-testsuite.sh` to decide which files/directories are packaged into standalone testsuite tarballs.
- - Record format:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
