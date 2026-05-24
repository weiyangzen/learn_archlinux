# Research: sources/virtualization-containers/qemu/tests/tcg/sh4/Makefile.target

Source group: `group-036977-c92cb6e9d042`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/tcg/sh4/Makefile.target`

- **Purpose**: SH4-specific test build/run overrides for QEMU TCG tests.
- **Important symbols/config**:
  - `run-signals` and `run-plugin-signals-with-%` are force-skipped via `$(call skip-test, ..., "BROKEN")`.
  - `VPATH += $(SRC_PATH)/tests/tcg/sh4` points make to SH4 test sources.
  - Per-test `CFLAGS += -O -g` for `test-macl`, `test-macw`, `test-addv`, `test-subv`.
  - `TESTS += ...` registers these binaries in the test suite.
- **Dependencies**: Relies on common TCG make infra (`skip-test`, `TESTS`, `SRC_PATH`) defined in higher-level makefiles.
- **Integration role**: Hooks SH4 ISA-validation microtests into the generic TCG test harness while quarantining known-flaky signal tests.
- **Risks**:
  - Permanent skip can hide regressions in signal handling on SH4.
  - `-O -g` can alter codegen-sensitive inline-asm behavior versus other optimization levels.
- **Study notes**: The explicit 10% flake comment indicates an unresolved nondeterministic runtime issue, likely outside these arithmetic tests.

---

### `sources/virtualization-containers/qemu/tests/tcg/sh4/test-addv.c`

- **Purpose**: Validates SH4 `addv` overflow behavior and T-bit extraction.
- **Important symbols/config**:
  - `addv(...)` helper executes:
    - `addv %2,%0` (signed add with overflow-to-T semantics),
    - `movt %1` (reads T flag into C variable).
  - Expected tuple checked: result register (`o`) and overflow/T (`c`).
  - Tests: `INT_MAX + 1` (overflow), `INT_MAX-1 + 1` (no overflow).
- **Dependencies**: C stdlib headers; GCC/Clang SH4 inline asm support; SH4 condition flag semantics.
- **Integration role**: Minimal correctness probe for translator/backend handling of overflow flag propagation.
- **Risks**:
  - Very small vector set; edge coverage is narrow.
  - Assumes compiler respects inline asm constraints with no extra clobbers needed.
- **Study notes**: This test is primarily about flag correctness, not arithmetic alone; `movt` is the key oracle.

---

### `sources/virtualization-containers/qemu/tests/tcg/sh4/test-macl.c`

- **Purpose**: Verifies SH4 `mac.l` (32-bit multiply-accumulate) into `MACH:MACL`, with and without saturation mode.
- **Important symbols/config**:
  - `mac_l(...)` binds C vars to special regs: `register uint32_t macl __asm__("macl")`, `mach`.
  - Inline asm: `mac.l @%0+,@%1+` uses post-increment memory operands.
  - Saturation mode controlled by `sets` / `clrs`; expected outputs in `Test.res[2]` indexed by `sat`.
  - `MACL_S_MIN/MAX` constants encode expected saturation bounds.
- **Dependencies**: SH4 special-register support in compiler, ISA semantics for `mac.l`, `sets/clrs`, and signed accumulation.
- **Integration role**: High-value translator test for special-register state, saturation mode, and arithmetic corner behavior.
- **Risks**:
  - Inline asm with special regs is toolchain-sensitive.
  - Expected values encode subtle architecture rules; easy to misread during maintenance.
  - No explicit clobber list may be fragile across compilers.
- **Study notes**: Includes boundary tests (INT32_MAX products, INT64_MIN transitions) and both saturating/non-saturating expectations, making it stronger than the scalar overflow tests.

---

### `sources/virtualization-containers/qemu/tests/tcg/sh4/test-macw.c`

- **Purpose**: Tests SH4 `mac.w` (16-bit multiply-accumulate) semantics across normal and saturation modes.
- **Important symbols/config**:
  - Same structural pattern as `test-macl.c`: bind `mach/macl`, execute `mac.w @%0+,@%1+`, combine result to 64-bit.
  - `Test.res[2]` stores expected non-sat/sat outcomes.
  - Uses mixed-sign and overflow-prone cases (`INT16_MAX * INT16_MAX`, large initial accumulators).
- **Dependencies**: SH4 compiler asm register binding; `mac.w` and saturation flag semantics.
- **Integration role**: Complements `mac.l` coverage for word-width MAC path and saturating accumulator behavior.
- **Risks**:
  - As with `mac.l`, correctness depends on precise special-register + flag handling in both compiler and emulator.
  - Hex literals are dense; interpretation mistakes are possible when extending vectors.
- **Study notes**: Good comparative fixture with `test-macl.c`; same harness strategy but different operand width and expected saturation behavior.

---

### `sources/virtualization-containers/qemu/tests/tcg/sh4/test-subv.c`

- **Purpose**: Validates SH4 `subv` signed-overflow behavior and T-bit result.
- **Important symbols/config**:
  - `subv(...)` helper runs `subv %2,%0` then `movt %1`, checks result + T flag.
  - Cases include overflow and non-overflow:
    - `INT_MIN - 1`, `INT_MAX - (-1)` (overflow),
    - `INT_MAX - 1`, `0 - 1`, `-1 - (-1)` (no overflow).
- **Dependencies**: Standard C libs; SH4 inline asm and condition-flag semantics.
- **Integration role**: Paired with `test-addv.c` to validate arithmetic overflow flag handling for subtraction path.
- **Risks**:
  - Limited corpus; does not sweep broader operand combinations.
  - Inline asm portability/toolchain behavior remains an implicit dependency.
- **Study notes**: The `movt` readback pattern is consistent across flag-oriented SH4 tests, suggesting a common style for future extensions.

