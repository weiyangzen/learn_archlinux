# Research: sources/virtualization-containers/qemu/tests/tcg/s390x/gdbstub/test-signals-s390x.py

Source group: `group-036976-22d8062389f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/tests/tcg/s390x/gdbstub/test-signals-s390x.py`

**Purpose**
- Validates that QEMU’s s390x gdbstub handles debugger breakpoints and signal-generating execution paths together without losing control-flow correctness.
- Specifically checks expected breakpoint hit counts across fault/restart-style sequences, then verifies clean program exit.

**Important symbols / configuration**
- `run_test()`: main test procedure.
- Breakpoints created by symbol name:
  - `illegal_op`
  - `stg`
  - `mvc_8`
  - later `_exit` for final status check.
- Control loop: `for _ in range(14): gdb.execute("c")` drives repeated continue events to traverse the expected breakpoint/signal pattern.
- Assertions via `report(...)`:
  - `illegal_op.hit_count == 1`
  - `stg.hit_count == 4`
  - `mvc_8.hit_count == 4`
  - exit status register check: `int(gdb.parse_and_eval("$r2")) == 0`.
- Entry wrapper: `main(run_test)` from shared harness.

**Dependencies**
- `gdb` Python API (`Breakpoint`, `execute`, `parse_and_eval`).
- `test_gdbstub` helpers:
  - `main` (test lifecycle harness)
  - `report` (result recording).
- Depends on symbolized guest test binary and s390x register conventions (`$r2` as return/exit status here).

**Integration role**
- Part of QEMU TCG s390x guest-debug test suite, invoked through `tests/guest-debug/run-test.py`.
- Acts as a regression guard for gdbstub behavior under mixed breakpoint and signal scenarios.

**Risks / fragility**
- Highly sequence-sensitive: fixed `14` continues assumes stable event ordering/count; emulator or test program changes can cause false failures.
- Symbol-name coupling (`illegal_op`, `stg`, `mvc_8`, `_exit`) requires those labels to remain present.
- Architecture-specific register assumption (`$r2`) is correct for this target but non-portable.

**Study notes**
- The expected counts imply repeated re-entry after faults/signals (comment notes “breakpoint, segv, breakpoint” cycles).
- Good reference for how QEMU gdbstub tests encode behavioral expectations through breakpoint hit accounting rather than only final exit code.

---

### FILE: `sources/virtualization-containers/qemu/tests/tcg/s390x/gdbstub/test-svc.py`

**Purpose**
- Verifies single-step (`si`) behavior across a sequence of s390x instructions including `svc` (supervisor call), ensuring gdbstub advances PC correctly instruction-by-instruction.

**Important symbols / configuration**
- `run_test()` performs linear stepping and instruction checks at each PC.
- Uses `gdb.execute("x/i $pc", False, True)` to fetch disassembly text and substring-match expected mnemonics in order:
  1. `lghi`
  2. `larl`
  3. `lgrl`
  4. `svc`
  5. `xgr`
  6. `svc`
- `gdb.execute("si")` between checks.
- Assertions via `report(..., "insn #N")`.
- Entry wrapper: `main(run_test)`.

**Dependencies**
- `gdb` Python API (`execute`).
- `test_gdbstub` harness (`main`, `report`).
- s390x disassembly formatting from GDB (tab/mnemonic text) and deterministic instruction stream in guest test code.

**Integration role**
- Targeted functional test within QEMU s390x gdbstub coverage for trap/syscall-adjacent stepping semantics.
- Complements broader signal/breakpoint tests by focusing on precise PC stepping around `svc`.

**Risks / fragility**
- String-match assertions depend on disassembler output formatting (`"mnemonic\t"`), which can vary across GDB versions/locales/options.
- Implicit dependence on exact instruction layout/order in compiled guest code.
- If stepping semantics around `svc` legitimately change, this test may fail without deeper diagnostic context.

**Study notes**
- This is a minimal, deterministic “trace oracle” style test: mnemonic-at-PC + one-step progression.
- Useful template for architecture-specific step-validation tests where raw register/state checking is less readable than mnemonic sequence checks.

