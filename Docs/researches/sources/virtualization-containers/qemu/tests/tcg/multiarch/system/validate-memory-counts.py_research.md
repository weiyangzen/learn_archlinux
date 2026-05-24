# Research: sources/virtualization-containers/qemu/tests/tcg/multiarch/system/validate-memory-counts.py

Source group: `group-036969-1354cc6c69c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/tcg/multiarch/system/Makefile.softmmu-target`

- **Purpose:** Aggregates multi-arch system-mode TCG tests and wires runtime targets for normal execution, gdbstub behavior, and plugin-backed memory instrumentation.
- **Important symbols/config:**
  - `MULTIARCH_SRC`, `MULTIARCH_SYSTEM_SRC`, `VPATH` establish source lookup.
  - `MULTIARCH_TEST_SRCS`/`MULTIARCH_TESTS` auto-discover `*.c` tests.
  - `ifneq ($(GDB),)` gates real gdbstub tests; fallback `run-gdbstub-%` skips with reason.
  - `MULTIARCH_RUNS` registers gdbstub runs.
  - `ifeq ($(CONFIG_PLUGIN),y)` adds `run-plugin-memory-with-libmem.so` with `PLUGIN_ARGS=region-summary=true` and post-check command to `validate-memory-counts.py`.
- **Dependencies:** Build/test framework macros (`run-test`, `skip-test`, `quiet-command`), `run-test.py`, target-provided `boot.S` + `__sys_outc`, `libmem.so`, and `QEMU`/`QEMU_OPTS`/`GDB`.
- **Integration role:** Connects per-arch boot/runtime support to shared multiarch test binaries; enables optional validation of plugin instrumentation against test self-reported counters.
- **Risks:** Silent test skipping when `GDB` unavailable; correctness depends on arch-specific bring-up (`CHECK_UNALIGNED`, boot glue); plugin validation sensitivity to target startup behavior (handled partly by `--bss-cleared` in Python tool but not set here).
- **Study notes:** This file is the orchestration layer; detailed semantics are in `memory.c`, gdb Python scripts, and plugin output checker.

---

### `sources/virtualization-containers/qemu/tests/tcg/multiarch/system/hello.c`

- **Purpose:** Minimal system-mode smoke test proving boot + `minilib` output path works (`Hello World`).
- **Important symbols/config:** `main()`, `ml_printf("Hello World\n")`.
- **Dependencies:** `minilib.h` only; no libc assumptions.
- **Integration role:** Baseline binary reused by at least one gdbstub scenario (`run-gdbstub-untimely-packet` uses `hello`).
- **Risks:** Very low coverage; success does not validate memory/interrupt/plugin paths.
- **Study notes:** Useful as a control case when diagnosing failures in more complex tests.

---

### `sources/virtualization-containers/qemu/tests/tcg/multiarch/system/interrupt.c`

- **Purpose:** External interruption/gdb control test scaffold; intended to be trivially passable but debuggable into non-terminating state.
- **Important symbols/config:**
  - `loop()` is deliberate infinite loop (`while (1)`) with comment about avoiding UB.
  - `main()` returns `0` by default.
- **Dependencies:** `minilib.h` (though not actively used in current body), gdbstub test harness in Makefile.
- **Integration role:** Backing binary for `run-gdbstub-interrupt`; behavior allows debugger-driven interruption scenarios.
- **Risks:** `loop()` not called in normal path, so interrupt behavior relies on debugger/script manipulating execution flow.
- **Study notes:** The value is in debugger orchestration, not standalone program logic.

---

### `sources/virtualization-containers/qemu/tests/tcg/multiarch/system/memory.c`

- **Purpose:** Core system-mode memory semantics test across page boundaries, alignment offsets, width variations, and signed-extension behavior; also emits read/write counters for plugin cross-checking.
- **Important symbols/config:**
  - Compile-time gate: `#ifndef CHECK_UNALIGNED #error ...`.
  - Test region: `TEST_SIZE = 4 * 4096`, aligned `test_data`.
  - Global counters: `test_read_count`, `test_write_count`; updated via `pdot()`.
  - Endianness helpers: `BYTE_SHIFT`, `BYTE_NEXT` branch on `__BYTE_ORDER__`.
  - Unsigned init/read pipelines: `init_ufns[]`, `read_ufns[]`, `do_unsigned_test()`, `do_unsigned_reads()`.
  - Signed read checks: `read_sfns[]`, `do_signed_reads()` with offset-dependent polarity logic and BE flip.
  - 64-bit variants guarded by `#if __SIZEOF_POINTER__ >= 8`.
  - Final machine-readable lines: `Test data start/end/read/write`, `Test complete`.
- **Dependencies:** `stdint.h`, `stdbool.h`, `minilib.h`; target ABI/compiler macros for endianness and pointer size; Makefile/plugin tooling consumes printed counters.
- **Integration role:** Primary workload for both functional memory correctness and plugin instrumentation validation (`libmem.so` + `validate-memory-counts.py`).
- **Risks:**
  - Assumes specific textual output format consumed by validator.
  - `reset_start_data()` uses `uint32_t *` while iterating by `offset` bytes, so clearing granularity is coarse versus message wording.
  - Heuristic byte-order/zero checks detect many issues but are not exhaustive architectural memory validation.
- **Study notes:** This is the key file for multiarch system-memory coverage; understand output contract and macro-guarded paths first when porting to new targets.

---

### `sources/virtualization-containers/qemu/tests/tcg/multiarch/system/validate-memory-counts.py`

- **Purpose:** Verifies plugin-reported memory region access counts match `memory` test self-reported totals within the `test_data` range.
- **Important symbols/config:**
  - `extract_counts()` parses `Test data start/end/read/write` lines from test output.
  - `parse_plugin_output()` parses CSV-like region summary (`Region Base, Reads, Writes, Seen all`) and aggregates regions where `start <= base < end`.
  - `--bss-cleared` compensates expected writes by `16384` (test region size).
  - Fails if `seen_all` is false or read/write totals mismatch.
- **Dependencies:** Python stdlib (`argparse`, `sys`); specific output formats from both memory binary and plugin summary.
- **Integration role:** Assigned in Makefile via `CHECK_PLUGIN_OUTPUT_COMMAND` for plugin test run; acts as pass/fail oracle for instrumentation completeness and count accuracy.
- **Risks:**
  - Parsing is format-fragile (exact prefixes, comma-space splitting, header expectations).
  - `seen_all` is overwritten per matching line, so final value depends on last matching region line.
  - Range logic uses region base only; does not model region length overlap.
- **Study notes:** Treat this as contract enforcement tooling; if plugin format changes, this script will likely need synchronized updates.

