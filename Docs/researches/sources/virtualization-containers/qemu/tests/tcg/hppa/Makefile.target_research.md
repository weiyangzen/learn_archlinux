# Research: sources/virtualization-containers/qemu/tests/tcg/hppa/Makefile.target

Source group: `group-036920-cc9aeab14633`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/tcg/hppa/Makefile.target`

**Purpose**
- HPPA-specific test harness adjustments for QEMU TCG tests.
- Masks known-flaky signal test behavior on `hppa-linux`.
- Registers HPPA-local test source path and enables the `stby` test build.

**Important symbols / configuration**
- `run-signals: signals` with `$(call skip-test, ...)`
  - Overrides normal signal test execution to skip with reason: broken pending VDSO support.
- `VPATH += $(SRC_PATH)/tests/tcg/hppa`
  - Adds HPPA test directory for source discovery.
- `TESTS += stby`
  - Adds `stby` binary to test set.
- `stby: CFLAGS += -pthread`
  - Ensures thread support for `stby.c` runtime mode switch coverage.

**Dependencies**
- QEMU TCG test framework macros/rules (`skip-test`, `TESTS` handling).
- Toolchain with pthread support.
- HPPA target-specific test execution context.

**Integration role**
- Acts as target overlay plugged into generic `tests/tcg` build flow.
- Encodes temporary architecture exception handling (signal/VDSO issue) while still validating HPPA instruction behavior via `stby`.

**Risks**
- Skip can hide regressions in HPPA signal handling if left indefinitely.
- Comment notes ~1% flaky failures; historical instability may mask real breakage patterns.
- Threaded test compile flag is per-target; missing or changed rule wiring could silently drop intended coverage.

**Study notes**
- Investigate upstream issue/work tracking for “awaiting vdso support”.
- Check whether HPPA signal test can be re-enabled once full VDSO unwind support lands.
- Confirm `stby` remains in `TESTS` after any test harness refactors.

---

### `sources/virtualization-containers/qemu/tests/tcg/hppa/stby.c`

**Purpose**
- Validates HPPA `stby` instruction semantics for byte-store variants (`stby,b` and `stby,e`) across byte offsets.
- Verifies behavior in both single-threaded (“serial”) and multithread-capable (“parallel mode enabled”) runtime states.

**Important symbols / behavior**
- `struct S { unsigned a, b, c; }`
  - Sentinel layout: test writes into `b`; `a`/`c` detect out-of-word corruption.
- `check(...)`
  - Asserts: `a == 0`, `c == 0`, and `b == expected`; exits immediately on mismatch.
- `TEST(INSN, OFS, E)` macro
  - Clears `s.b`, executes inline asm store into `&s.b + OFS`, then validates full-word result.
  - Uses `"memory"` clobber to prevent reordering across asm boundary.
- `test("serial"/"parallel")`
  - Runs all offset/variant cases:
    - `stby,b`: expects low-byte progressive write pattern.
    - `stby,e`: expects high-byte progressive write pattern.
- `pthread_create(...)` in `main`
  - Starts a dummy thread to switch runtime into parallel mode before rerunning tests.

**Dependencies**
- libc: `stdio`, `stdlib`, `string`.
- `pthread` for thread creation.
- GCC/compatible inline assembly support targeting HPPA mnemonics.
- Correct compiler/ABI assumptions for `unsigned` width (implicitly 32-bit expected by constants/formatting).

**Integration role**
- Architecture-conformance micro-test under QEMU TCG HPPA suite.
- Guards against regressions in translated memory-store byte-lane behavior and endianness-sensitive effects.
- Complements Makefile’s `-pthread` requirement to exercise both runtime modes.

**Risks**
- Assumes 32-bit `unsigned`; porting to unusual ABI could invalidate formatting/expectations.
- Inline asm syntax and instruction availability are compiler/target sensitive.
- No `pthread_join`; acceptable for short-lived test but could be flagged in stricter harnesses.
- Immediate `exit(1)` on first failure reduces multi-failure diagnostics granularity.

**Study notes**
- Compare expected word patterns with HPPA ISA docs for `stby,b` vs `stby,e` byte positioning.
- Verify whether “parallel mode” here reflects QEMU TB/TCG concurrency-relevant state or only libc threading state.
- If extending, add explicit endian/word-size assertions to document assumptions.

