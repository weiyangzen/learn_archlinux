# Research: sources/virtualization-containers/qemu/tests/guest-debug/test_gdbstub.py

Source group: `group-036856-47cd42e7db77`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tests/guest-debug/run-test.py`

**Purpose**
- CLI test runner that launches a QEMU target with gdbstub enabled, then runs a GDB batch script against it and returns test status.
- Acts as the process orchestrator between QEMU (inferior) and GDB (test driver).

**Important symbols / configuration**
- `get_args()`: defines runner interface (`--qemu`, `--binary`, `--test`, `--qargs`, `--gdb`, `--gdb-args`, `--output`, `--stderr`, `--no-suspend`, trailing `test_args`).
- GDB auto-discovery: prefers `gdb-multiarch`, then `gdb`.
- Socket setup: `TemporaryDirectory("qemu-gdbstub")` + `gdbstub.socket` UNIX socket path.
- QEMU launch mode split:
  - `"system" in args.qemu`: uses `-gdb unix:path=...,server=on` and optional `-S`.
  - else (user-mode): uses `-g <socket>[,suspend=n]`.
- GDB command assembly:
  - forced non-interactive flags: `-q -n -batch`
  - `-ex` commands: disable pagination/confirm, `target remote <socket>`
  - optional test script: `-x <script>` and injected `py sys.argv=...` for script args.
- Return handling: if GDB exits `>128` (signal/crash), marks as skip (`exit(0)`), not failure.

**Dependencies**
- Python stdlib: `argparse`, `subprocess`, `shutil`, `shlex`, `os`, `time.sleep`, `tempfile`.
- External tools/binaries: QEMU build under test, GDB executable, test binary, optional GDB Python script.
- Runtime env propagation: augments `PYTHONPATH` with current test directory (for helper imports).

**Integration role**
- Entry-point wrapper used by guest-debug gdbstub tests.
- Supplies transport/socket details and environment so test scripts (like `test_gdbstub.py`-based tests) can run consistently in CI.
- Normalizes failure semantics to avoid flaking on GDB internal crashes.

**Risks / edge cases**
- Command construction uses string concatenation + `shell=True` for GDB call; quoting/injection risk if args are untrusted.
- `if "system" in args.qemu` is heuristic and path-name dependent.
- Fixed `sleep(1)` race window before GDB attach may be brittle on slow/loaded systems.
- Output/stderr files are opened but not explicitly closed.
- `py sys.argv={args.test_args}` relies on Python expression formatting; unusual argument content may misparse.

**Study notes**
- Compare suspend behavior (`-S` vs `suspend=n`) across system/user QEMU and how tests depend on startup halt state.
- Validate expected GDB exit codes in your CI environment (especially signal mapping and skip policy).
- If extending, consider safer argv-based subprocess invocation for GDB to reduce quoting fragility.

---

## `sources/virtualization-containers/qemu/tests/guest-debug/test_gdbstub.py`

**Purpose**
- Shared helper module for GDB Python test scripts.
- Provides a `main()` harness that validates attachment state, runs a test callback, tracks failures, and exits GDB with status.

**Important symbols / configuration**
- Global `fail_count`: accumulated test failures.
- `gdb_exit(status)`: exits GDB via `gdb.execute("exit ...")`.
- `arg_parser` subclass: overrides `ArgumentParser.exit()` to print a test-specific error and fail via `gdb_exit(1)`.
- `report(cond, msg)`: PASS/FAIL printer and failure accounting.
- `main(test, expected_arch=None)` flow:
  - checks selected inferior + architecture; optional architecture assertion.
  - skips cleanly if not connected or `$pc == 0`.
  - runs provided `test()` callback with exception capture/traceback.
  - optional interactive debugging shell when `QEMU_TEST_INTERACTIVE` is set.
  - attempts `gdb.execute("kill")` cleanup.
  - prints summary and exits with `fail_count`.

**Dependencies**
- Python modules: `argparse`, `os`, `sys`, `traceback`.
- GDB Python API: `gdb` module (`selected_inferior`, `parse_and_eval`, `execute`, exceptions).

**Integration role**
- Imported by concrete GDB test scripts invoked by `run-test.py`.
- Centralizes standard attach checks, reporting format, skip semantics, and process teardown so individual tests focus on assertions.

**Risks / edge cases**
- Uses bare `except:` around `test()`; catches all exceptions including unexpected system-level ones, then re-raises after bookkeeping.
- Global mutable `fail_count` can surprise if reused across multiple logical test runs in one interpreter session.
- `gdb.execute("kill")` errors are ignored, which is pragmatic but may hide cleanup regressions.
- Skip condition `$pc == 0` assumes invalid state; architecture-specific corner cases could exist.

**Study notes**
- Follow expected output contract (`PASS:`, `FAIL:`, `SKIP:` lines) since external harnesses may parse these.
- For new tests, structure assertions through `report()` and let `main()` own exit/cleanup behavior.
- `QEMU_TEST_INTERACTIVE` is useful for local debugging of flaky failures without changing test code.

