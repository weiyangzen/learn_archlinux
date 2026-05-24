# Research: sources/virtualization-containers/qemu/tests/qemu-iotests/qcow2_format.py

Source group: `group-036885-7682f349b754`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tests/qemu-iotests/qcow2_format.py`

- **Purpose:** Binary parser/serializer helpers for qcow2 headers and header extensions, with special handling for the qcow2 bitmap extension; also provides human-readable and JSON dumps for iotest tooling.
- **Important symbols/config:**
  - `Qcow2StructMeta` + `Qcow2Struct`: declarative struct decoding via `fields` and big-endian `struct` format generation.
  - Field format helpers: `Flags64`, `BitmapFlags`, `Enum`.
  - Bitmap model: `Qcow2BitmapExt`, `Qcow2BitmapDirEntry`, `Qcow2BitmapTable`, `Qcow2BitmapTableEntry`.
  - Header/extension model: `QcowHeader`, `QcowHeaderExtension`, `QCOW2_EXT_MAGIC_BITMAPS`.
  - JSON path uses `ComplexEncoder` + per-class `to_json()`.
- **Dependencies:** Python stdlib only (`struct`, `json`, `string`). Depends on callers passing a seekable binary file descriptor at correct offsets.
- **Integration role:** Used by qemu-iotests utilities to introspect/modify qcow2 metadata without invoking external tools; bridges raw on-disk format to test-readable output.
- **Risks / sharp edges:**
  - Tight coupling to qcow2 layout details; malformed images can cause asserts/exceptions.
  - `QcowHeader.update()` uses `buf = buf[0:header_bytes-1]`, which looks like a potential off-by-one truncation risk when rewriting headers.
  - `update_extensions()` mutates `self.extensions` by appending terminator extension; repeated calls can accumulate terminators unless managed by caller.
  - ASCII decode for bitmap names assumes valid ASCII.
- **Study notes:** Read from `QcowHeader.__init__()` downward, then `QcowHeaderExtension` branching on magic, then bitmap classes; that gives the on-disk traversal order.

---

## `sources/virtualization-containers/qemu/tests/qemu-iotests/qed.py`

- **Purpose:** CLI/module for low-level QED image manipulation and intentional metadata corruption for test scenarios.
- **Important symbols/config:**
  - Constants/format: `QED_F_NEED_CHECK`, `header_fmt`, `field_names`, `table_elem_fmt`.
  - Core class: `QED` (`load_header`, `load_l1_table`, `read_table`, `write_table`, raw read/write).
  - Corruption helpers: `corrupt_table_duplicate`, `corrupt_table_invalidate`.
  - Commands: `cmd_show`, `cmd_duplicate`, `cmd_invalidate`, `cmd_need_check`, `cmd_zero_cluster`, `cmd_copy_metadata`.
- **Dependencies:** stdlib (`struct`, `random`, `optparse`, `sys`), direct file I/O.
- **Integration role:** Standalone iotest support tool for crafting damaged or altered QED images and toggling feature bits to validate repair/check paths.
- **Risks / sharp edges:**
  - Mixed Python 2/3 style (`xrange`, string joins over packed bytes) can break under strict Python 3 without compatibility patches.
  - Corruption ops are intentionally destructive; no safety/backup checks.
  - Minimal input validation for offsets/sizes; can write inconsistent metadata.
- **Study notes:** Start from `main()` command dispatch, then inspect each `cmd_*` for mutation semantics. `copy-metadata` is useful for understanding which structures are considered metadata-only.

---

## `sources/virtualization-containers/qemu/tests/qemu-iotests/testenv.py`

- **Purpose:** Central environment/bootstrap manager for qemu-iotests execution (paths, binaries, env vars, options, runtime toggles).
- **Important symbols/config:**
  - `TestEnv.env_variables`: canonical exported env surface.
  - Directory setup: `init_directories()` (`PYTHONPATH`, `TEST_DIR`, `SOCK_DIR`, `SAMPLE_IMG_DIR`).
  - Binary resolution: `init_binaries()` (`QEMU_PROG`, `QEMU_IMG_PROG`, `QEMU_IO_PROG`, `QEMU_NBD_PROG`, `QSD_PROG`, venv warning logic).
  - Runtime shaping: cache/aio/misalign/image-format-specific options (`luks`, `vmdk` defaults), `QEMU_DEFAULT_MACHINE` via `get_default_machine()`.
  - `prepare_subprocess()` injects debug and auto-prefixes python3 scripts.
- **Dependencies:** stdlib-heavy (`os`, `pathlib`, `subprocess`, `tempfile`, `glob`, etc.); expects built QEMU artifacts in build tree unless overridden by env.
- **Integration role:** Shared setup layer consumed by test runner and tests so each process sees consistent toolchain and behavior knobs.
- **Risks / sharp edges:**
  - Mutates process environment in one branch (`del os.environ['GDB_OPTIONS']`), which can surprise external callers.
  - Hard exits (`sys.exit`) on missing binaries reduce composability as a library.
  - Defaulting `self.python` to configure-time venv may mask host interpreter mismatch issues if venv disappears.
- **Study notes:** Map constructor flow: lightweight attribute setup -> `init_directories` -> optional early return on `dry_run` -> `init_binaries` -> option synthesis.

---

## `sources/virtualization-containers/qemu/tests/qemu-iotests/testrunner.py`

- **Purpose:** Executes iotests, compares output with references, reports status (normal or TAP), tracks elapsed-time cache, and supports multiprocessing.
- **Important symbols/config:**
  - Diff pipeline: `file_diff()` trims trailing whitespace before unified diff.
  - Timing cache: `LastElapsedTime` keyed by `test -> imgproto -> imgfmt`.
  - Result model: `TestResult(status, description, elapsed, diff, casenotrun, interrupted)`.
  - Runner core: `TestRunner.do_run_test()`, `run_test()`, `run_tests()`, `run_tests_pool()`.
  - Regeneration switch: `QEMU_IOTESTS_REGEN` updates expected output files on mismatch.
- **Dependencies:** stdlib (`subprocess`, `multiprocessing.Pool`, `difflib`, `json`, etc.) plus local `TestEnv`.
- **Integration role:** Main orchestration layer between selected tests and environment, including per-test isolated `TEST_DIR`/`SOCK_DIR`, output capture, ASAN log handling, and summary reporting.
- **Risks / sharp edges:**
  - `run_tests_pool()` uses class-level `shared_self`; workable for process workers but global mutable state is brittle.
  - Missing executable test path causes `sys.exit` instead of structured failure in one branch.
  - Whitespace-trimming diff can hide meaningful trailing-space regressions by design.
  - Auto-regeneration (`QEMU_IOTESTS_REGEN`) can accidentally bless wrong output if used carelessly.
- **Study notes:** For behavior tracing, follow `run_tests()` control flow first (single vs multi-job), then inspect `do_run_test()` for pass/fail/not-run conditions and artifact paths (`.out.bad`, `.notrun`, `.casenotrun`, ASAN logs).

