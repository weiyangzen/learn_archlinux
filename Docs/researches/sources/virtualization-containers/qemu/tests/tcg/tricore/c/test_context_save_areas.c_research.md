# Research: sources/virtualization-containers/qemu/tests/tcg/tricore/c/test_context_save_areas.c

Source group: `group-036980-316b37251d34`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tests/tcg/tricore/c/crt0-tc2x.S`

**Purpose**
- TriCore TC2x startup/runtime shim for bare-metal TCG tests: sets machine state, initializes memory/runtime tables, calls `main`, then reports result via test device.

**Important symbols/configuration**
- Entry and startup flow: `_start` -> `_startaddr` -> `__init_csa` -> `__clear_table_func` -> `__copy_table_func` -> `main` -> `_exit`.
- TC2xxx BMI header words at top of `.startup_code` section.
- Stack/control symbols expected from linker script: `__USTACK`, `__ISTACK`, `__CSA_BEGIN`, `__CSA_END`, `__clear_table`, `__copy_table`, `__TESTDEVICE`.
- Trap setup: `first_trap_table` loaded into `$btv`; `trapentry` macro builds 8 trap vectors.
- Small data base pointers initialized: `_SMALL_DATA_`..`_SMALL_DATA4_` into `%a0/%a1/%a8/%a9`.
- PSW handling toggles CDE/GW bits around privileged/global-register access.

**Dependencies**
- TriCore ISA/CSR semantics (`$psw`, `$isp`, `$btv`, `$pcxi`, `$lcx`, `$fcx`).
- Linker-provided memory layout/tables and ABI expectations.
- QEMU test device convention for pass/fail signaling (`_exit` writes code to `__TESTDEVICE` then `debug`).

**Integration role**
- Replaces libc crt for these tests; provides deterministic boot path and failure trapping so QEMU TCG can validate CPU/runtime behavior (stacking, CSA chain, BSS/data init, trap handling).

**Risks**
- Hard dependency on correct linker symbols/alignments; bad tables or bounds can corrupt memory early.
- `__clear_table`/`__copy_table` rely on `-1` sentinel lengths; malformed table can loop or clobber memory.
- Trap handler always routes to `_exit`; useful for tests but not diagnosable beyond encoded code.
- Device/CSR assumptions are TriCore-specific and non-portable.

**Study notes**
- Verify corresponding linker script defines all `__*` symbols and table formats.
- Confirm `__TESTDEVICE` mapping vs test harness expectations.
- Check whether all tests link this crt object explicitly and whether TC2x-only BMI header is gated correctly.

---

## `sources/virtualization-containers/qemu/tests/tcg/tricore/c/test_boot_to_main.c`

**Purpose**
- Minimal boot smoke test: prove startup reaches `main` and can execute one assertion.

**Important symbols/configuration**
- `main(int argc, char **argv)` ignores args.
- Calls `testdev_assert(1)` (always true), returns `0`.

**Dependencies**
- `testdev_assert.h` for assertion side effects/device signaling.
- crt startup (`crt0-tc2x.S`) to invoke `main`.

**Integration role**
- Baseline “boot-to-main” validation in TriCore TCG suite; isolates startup path from functional logic.

**Risks**
- Very low coverage: cannot catch many runtime init bugs beyond catastrophic boot failures.
- Assumes harness treats return path/`_exit` device write as pass condition.

**Study notes**
- Useful as first triage test when debugging startup regressions before deeper functional tests.

---

## `sources/virtualization-containers/qemu/tests/tcg/tricore/c/test_context_save_areas.c`

**Purpose**
- Validates CSA (context save area) setup indirectly via recursive calls.

**Important symbols/configuration**
- Recursive `fib(int n)` with base cases `1/2`, tested at `fib(10) == 55`.
- `main` asserts result then returns `0`.

**Dependencies**
- `testdev_assert.h` for failure signaling.
- Correct CSA initialization in `__init_csa`; recursion stresses call-context management.

**Integration role**
- Functional regression test tied to startup’s CSA chain programming (`PCXI/LCX/FCX`), not just arithmetic.

**Risks**
- Recursive depth is modest; may miss edge CSA exhaustion behaviors.
- If compiler optimizations alter recursion shape, stress profile could change.

**Study notes**
- Good candidate to extend with deeper recursion/iterative cross-checks when testing CSA corner cases.

---

## `sources/virtualization-containers/qemu/tests/tcg/tricore/c/testdev_assert.h`

**Purpose**
- Tiny assertion helper for bare-metal test signaling through a memory-mapped test device.

**Important symbols/configuration**
- Global pointer definition: `int *testdev = (int *)0xf0000000;`
- `FAIL` constant = `1`.
- `testdev_assert(int condition)`: on false writes `FAIL` to device then executes `asm("debug")`.

**Dependencies**
- Assumes `0xf0000000` is a valid MMIO endpoint in QEMU test environment.
- Depends on debugger/trap behavior for `debug` instruction.

**Integration role**
- Common failure path for C tests; complements crt `_exit` path (which writes result code via `__TESTDEVICE` symbol).

**Risks**
- Header defines a non-`static` global (`testdev`): multiple-definition risk if linked from multiple translation units in one binary.
- No pass-path write; success depends on external convention (e.g., `_exit`/return handling).
- `asm("debug")` is toolchain/ISA-specific and non-portable.

**Study notes**
- Consider changing `testdev` to `static` or `extern`+single definition if multi-file tests are added.
- Align failure and exit signaling conventions to avoid ambiguity between assert fail and normal exit.

