# Research: sources/virtualization-containers/qemu/tests/tcg/x86_64/Makefile.softmmu-target

Source group: `group-036981-cc61eb14b356`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/tests/tcg/x86_64/Makefile.softmmu-target`

- **Purpose:** Builds and runs x86_64 *system-mode* TCG tests from `tests/tcg/x86_64/system`, including custom boot/runtime objects.
- **Important symbols/config:**
  - `X64_SYSTEM_SRC`, `X64_SYSTEM_TESTS`, `VPATH` discover test `.c` files.
  - `CRT_OBJS=boot.o`, `LINK_SCRIPT=kernel.ld`, `LDFLAGS` force custom linker script + `elf_x86_64`, static/no-stdlib link.
  - `CFLAGS+=-nostdlib -ggdb -O0` prioritizes debuggability/determinism.
  - `QEMU_OPTS += ... -kernel` uses debugcon + isa-debug-exit device path for pass/fail signaling.
  - Conditional plugin run target (`run-plugin-patch-target-with-libpatch.so`) under `CONFIG_PLUGIN=y`.
- **Dependencies:** GCC/binutils, `boot.S`, `kernel.ld`, `$(MINILIB_OBJS)`, QEMU test harness variables (`TESTS`, `EXTRA_RUNS`, plugin infra).
- **Integration role:** System-test make fragment included by higher-level TCG makefiles; contributes test binaries plus plugin-specific run entries.
- **Risks:** Tight coupling to linker script/boot object ABI; `-nostdlib` means missing helper symbols fail at link time; plugin target only present with plugin-enabled builds.
- **Study notes:** Good reference for “bare-metal style” test setup in QEMU TCG (custom entry, kernel blob, debug exit channel).

---

### FILE: `sources/virtualization-containers/qemu/tests/tcg/x86_64/Makefile.target`

- **Purpose:** Defines x86_64 *user-mode* TCG tests and their per-test build/run flags.
- **Important symbols/config:**
  - Includes i386 test makefile first (`tests/tcg/i386/Makefile.target`).
  - `X86_64_TESTS` adds issue-regression tests (`test-2413`, plus linux-user-only set like `vsyscall`, `noexec`, `cmpxchg`, `adox`, `fma`).
  - `ifeq ($(filter %-linux-user,$(TARGET)),...)` gates tests requiring linux-user semantics.
  - Per-target flags: `adox: CFLAGS=-O2`, pthread flags for `cross-modifying-code`, `-cpu max` for SSSE3 run targets.
- **Dependencies:** Shared multiarch test lists, source files in `tests/tcg/x86_64/*.c`, host toolchain + pthread/libm/libc where needed.
- **Integration role:** Primary manifest for which x86_64 user-mode tests are built/run for a given `TARGET`.
- **Risks:** Linux-user gating can hide regressions in other target modes; per-test `CFLAGS` override (`=`) can accidentally drop inherited flags.
- **Study notes:** Start here when tracing “why a test did/didn’t run” for x86_64 TCG user-mode CI.

---

### FILE: `sources/virtualization-containers/qemu/tests/tcg/x86_64/adox.c`

- **Purpose:** Validates `ADOX` behavior (result + overflow-flag carry chain semantics) for 64-bit and 32-bit forms.
- **Important symbols/config:**
  - `adoxq()` and `adoxl()` inline asm seed OF via `addl $0x7fffffff, %k1`, execute `adox`, then `seto`.
  - Uses `%k` and `%b` modifiers to constrain width/flag capture.
  - Assertions cover zero/add-carry/overflow edge cases and 32-bit truncation behavior.
- **Dependencies:** x86_64 compiler/assembler support for BMI2/ADOX-family encoding and correct inline asm constraints.
- **Integration role:** Regression guard for TCG flag handling of `ADOX` across operand widths.
- **Risks:** Sensitive to compiler asm constraint interpretation and optimization; architecture feature availability can affect execution on non-emulated runs.
- **Study notes:** Useful minimal pattern for testing OF-driven arithmetic instructions independent from CF chain (`ADCX`).

---

### FILE: `sources/virtualization-containers/qemu/tests/tcg/x86_64/cmpxchg.c`

- **Purpose:** Checks `cmpxchg` byte/word/dword forms return expected accumulator value.
- **Important symbols/config:**
  - Shared global `mem` is modified via `cmpxchgb/w/l`.
  - Inline asm binds output to `rax` (`"=a"(ret)`) and input expected value through `"a"(orig)`.
  - `main()` verifies return equals original test value for each size form.
- **Dependencies:** GNU inline asm on x86_64; C `assert`.
- **Integration role:** Verifies TCG emulation for size-specific `cmpxchg` behavior and accumulator/result path.
- **Risks:** Only tests one success-path shape; does not explicitly assert memory post-state or mismatch path behavior.
- **Study notes:** Compact example of operand-size suffix testing via `%b/%w` and full-width register constraints.

---

### FILE: `sources/virtualization-containers/qemu/tests/tcg/x86_64/cross-modifying-code.c`

- **Purpose:** Stress-tests cross-thread self/cross-modifying code patterns while code executes.
- **Important symbols/config:**
  - `add1_or_nop` emitted in writable+executable section (`.rwx`) as raw bytes (`addq` opcode).
  - Worker thread atomically swaps first 4 bytes at function address with NOP pattern (`0x0026748d`) using `__atomic_exchange_n`.
  - Control protocol via `THREAD_WAIT/PATCH/STOP`; main loop executes function `COUNT` times.
- **Dependencies:** `pthread`, C11 atomics builtins, executable writable section support.
- **Integration role:** Detects TCG/JIT invalidation or TB coherency bugs under non-cooperative code patching.
- **Risks:** RWX assumptions may be blocked on hardened hosts; timing-sensitive test shape could be flaky on unusual schedulers.
- **Study notes:** Encodes three real-world patching models from comment context (SDM cooperative, kernel int3, user-space atomics).

---

### FILE: `sources/virtualization-containers/qemu/tests/tcg/x86_64/float_convd.ref`

- **Purpose:** Golden reference output for double-precision source conversion tests (to single/int32/int64/uint32/uint64) across rounding modes.
- **Important symbols/config:**
  - Sections for `Rounding to nearest/upwards/downwards/to zero`.
  - Tracks both numeric outputs and exception flags (`INVALID`, `INEXACT`, `UNDERFLOW`, `OVERFLOW`).
  - Includes NaN payload/sign behavior, infinities, denormals, boundary magnitude cases.
- **Dependencies:** Consumed by a corresponding test program/harness that compares emitted text with this reference.
- **Integration role:** Oracle file for regression detection in floating-point conversion and IEEE-754 exception semantics.
- **Risks:** Text-reference brittleness (format changes break diff); duplicated vectors increase maintenance overhead; platform-dependent formatting must stay normalized.
- **Study notes:** High-value for auditing tininess/rounding policy correctness and NaN quieting/payload propagation expectations.

---

### FILE: `sources/virtualization-containers/qemu/tests/tcg/x86_64/float_convs.ref`

- **Purpose:** Golden reference for single-precision source conversion tests (to double and integer types) under all rounding modes.
- **Important symbols/config:**
  - Same four rounding-mode partitions as `float_convd.ref`.
  - Emphasizes signaling-vs-quiet NaN handling (`INVALID` differences), denormal inputs, saturation/invalid on oversized integer conversion.
  - Captures expected bit-pattern-preserving float widening (`f32 -> f64`) plus integer conversion flags.
- **Dependencies:** Paired conversion test binary and line-by-line comparison harness.
- **Integration role:** Ensures deterministic, architecture-expected behavior for f32 conversion semantics in TCG.
- **Risks:** Large static oracle can conceal accidental duplicate/omitted cases; any non-deterministic formatting in producer test can cause false failures.
- **Study notes:** Compare with `float_convd.ref` to map asymmetries between narrowing and widening conversion behavior.

---

### FILE: `sources/virtualization-containers/qemu/tests/tcg/x86_64/fma.c`

- **Purpose:** Tests fused-multiply-add corner cases, including NaN/invalid handling and FTZ/underflow flag semantics.
- **Important symbols/config:**
  - `do_fmadd()` manipulates MXCSR directly (`stmxcsr/ldmxcsr`), clears flags, optionally sets FTZ, executes `vfmadd231sd`.
  - Returns result bits and low 6 MXCSR flag bits for validation.
  - `tests[]` table defines input bit patterns, FTZ mode, expected output, expected flags.
- **Dependencies:** AVX/FMA instruction support in emulation path, correct MXCSR emulation, stdio for trace output.
- **Integration role:** Precision-sensitive regression test for IEEE behavior in TCG FMA implementation.
- **Risks:** Host/compiler needing FMA-capable assembly acceptance; subtle failures if MXCSR save/restore or flag masking diverges.
- **Study notes:** Excellent template for instruction-level FP tests using raw bit patterns and explicit status-register checks.

---

### FILE: `sources/virtualization-containers/qemu/tests/tcg/x86_64/noexec.c`

- **Purpose:** x86_64 adapter for shared `noexec` test logic validating execution faults on non-executable mappings.
- **Important symbols/config:**
  - Includes shared harness `../multiarch/noexec.c.inc`.
  - Arch hooks: `arch_mcontext_pc()` reads `REG_RIP`, `arch_mcontext_arg()` reads `REG_RDI`, `arch_flush()` no-op.
  - Inline asm labels (`noexec_1`, `noexec_2`, `noexec_end`) define test code region and entry offsets.
  - Four scenarios: fallthrough/jump and cross-page variants with expected signal PC/arg offsets.
- **Dependencies:** Linux `mcontext_t` layout and register macros; shared multiarch harness behavior.
- **Integration role:** Supplies architecture-specific register decoding and code snippets so generic NX test framework can run on x86_64.
- **Risks:** Assumes specific ucontext register ABI; cross-page offset math is fragile if instruction bytes/layout change.
- **Study notes:** Good pattern for multiarch test factoring: generic harness + minimal arch glue.

---

### FILE: `sources/virtualization-containers/qemu/tests/tcg/x86_64/test-1648.c`

- **Purpose:** Regression test for issue 1648 involving ABI transition and stack alignment during signal handling.
- **Important symbols/config:**
  - `foo()` uses `__attribute__((ms_abi))`; `bar()` uses default SysV ABI.
  - Signal handler calls `foo()` after `raise(SIGUSR1)`.
  - Comment explains compiler must save XMM6-XMM15; misaligned stack would fault on `movaps/movdqa`.
- **Dependencies:** POSIX signals, compiler support for `ms_abi` attribute on x86_64.
- **Integration role:** Catches emulation/runtime bugs where signal-frame or call-frame alignment violates ABI expectations.
- **Risks:** Optimization/codegen differences may alter exact prologue instructions but still exercise alignment path.
- **Study notes:** Minimal repro for mixed-ABI + signal path correctness.

---

### FILE: `sources/virtualization-containers/qemu/tests/tcg/x86_64/test-2175.c`

- **Purpose:** Regression test for carry-flag behavior after `blsi`, validated via `setc` and `pushf/pop`.
- **Important symbols/config:**
  - `test_setc()` executes `blsi` then `setc`.
  - `test_pushf()` executes `blsi` then snapshots flags with `pushf; pop`.
  - Assertions expect carry bit set for input `0xedbf530a`.
- **Dependencies:** BMI1 `blsi` semantics, inline asm constraints.
- **Integration role:** Guards against incorrect flags propagation/translation in TCG for BMI instructions.
- **Risks:** Single input vector; does not cover zero-input special case where CF behavior differs.
- **Study notes:** Combines two independent flag-observation methods, which helps isolate test-harness artifacts.

---

### FILE: `sources/virtualization-containers/qemu/tests/tcg/x86_64/test-2413.c`

- **Purpose:** Regression test for issue 2413 around shifts and flag-derived values using `setcc` + variable count shifts.
- **Important symbols/config:**
  - `test()` zeroes `eax/edx`, tests bit `0x20` in `cl`, uses `sete/setne`, then shifts both by `cl`.
  - Loop for `c=0..63` asserts expected wrap (`c & 0x1f`) and bit-5 branch behavior.
- **Dependencies:** x86 shift-count masking rules, inline asm register constraints (`a`,`d`,`c`).
- **Integration role:** Validates correct interaction between flags, partial registers, and shift semantics in TCG.
- **Risks:** Assumes 32-bit shift behavior via `shll`; subtle if translator mishandles CL masking or setcc zero-extension.
- **Study notes:** Strong targeted coverage of edge counts (`>=32`) often implicated in translator bugs.

---

### FILE: `sources/virtualization-containers/qemu/tests/tcg/x86_64/vsyscall.c`

- **Purpose:** Checks linux-user handling of legacy x86_64 vsyscall `time()` entrypoint.
- **Important symbols/config:**
  - Hardcoded `VSYSCALL_PAGE` (`0xffffffffff600000`) and `TIME_OFFSET` (`0x400`).
  - Casts address to `time_t (*)(time_t *)` and calls it directly.
- **Dependencies:** Linux kernel/userspace behavior for vsyscall emulation/availability; libc-independent direct call.
- **Integration role:** Ensures QEMU linux-user correctly maps/emulates fixed vsyscall page semantics.
- **Risks:** Host kernels can vary vsyscall mode (emulate/none/native); test relevance tied to linux-user environment configuration.
- **Study notes:** Useful for debugging compatibility with old binaries that still rely on fixed-address vsyscalls.

