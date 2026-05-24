# Research: sources/virtualization-containers/qemu/tests/tcg/riscv64/Makefile.softmmu-target

Source group: `group-036974-3d9ee654ddc8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/riscv64/Makefile.softmmu-target`
- **Purpose:** Build and run RISC-V64 **system-mode** TCG tests with semihosting on `virt`.
- **Important symbols/config:**
  - `LINK_SCRIPT=.../semihost.ld`, `LDFLAGS=-T ...` forces fixed bare-metal layout.
  - Pattern rules compile `.S` and link raw ELF test images.
  - `QEMU_OPTS += -M virt -display none -semihosting -device loader,file=` loads ELF directly.
  - `EXTRA_RUNS` defines explicit run targets (`issue1060`, `mepc-masking`, plugin tests, `crc32`).
  - `run-test-crc32` uses `-cpu rv64,xlrbr=true` (explicit extension knob).
  - `undefine MULTIARCH_TESTS` disables multiarch system tests.
- **Dependencies:** QEMU system binary, semihosting support, linker script, optional TCG plugin `../plugins/libdiscons.so`.
- **Integration role:** Entry point for CI/meson test harness execution of RISC-V softmmu-specific regressions.
- **Risks:** Relative plugin path fragility; CPU feature options can drift with QEMU CPU property naming; fixed machine/loader assumptions.
- **Study notes:** This file is the orchestration layer; per-test behavior lives in `.S/.c` sources.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/riscv64/Makefile.target`
- **Purpose:** Register riscv64 user/target tests and per-test CPU/flag tweaks.
- **Important symbols/config:**
  - Adds `test-div`, `noexec`, `test-noc`, `test-aes`, `test-fcvtmod`.
  - `test-noc`: `-nostdlib -static`, run with `-cpu rv64,c=false` to disable compressed instructions.
  - `test-aes`: run with `-cpu rv64,zk=on`.
  - `test-fcvtmod`: compile with `-march=rv64imafdc`, static link, run with `-cpu rv64,d=true,zfa=true`.
- **Dependencies:** Toolchain accepting listed `-march`/CPU props; QEMU honoring extension toggles.
- **Integration role:** Couples ISA-feature tests to required virtual CPU configuration.
- **Risks:** Mismatch between compile-time ISA and run-time CPU flags can yield false failures.
- **Study notes:** Good map of which tests target `C`, `Zk`, and `Zfa/D` functionality.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/riscv64/doubletrap.S`
- **Purpose:** Validate trap/interrupt behavior around machine software interrupt leading to illegal instruction handling (“double trap” scenario).
- **Important symbols/config:**
  - Sets `mtvec` to vectored mode (`trap + 1`).
  - Enables machine software interrupts (`mie`/`mstatus` bits).
  - Writes MSIP MMIO (`0x02000000`) to trigger interrupt.
  - Trap table routes machine software interrupt slot to an illegal custom instruction.
  - Checks `mcause == 2` in `illegal_insn`, exits via semihosting (`ADP_Stopped_ApplicationExit`).
- **Dependencies:** QEMU `virt` CLINT mapping, semihosting exit sequence.
- **Integration role:** Regression for nested/stacked trap dispatch correctness.
- **Risks:** Hard-coded CLINT address and fixed trap slot assumptions; timeout loop is heuristic.
- **Study notes:** `.option norvc` ensures 32-bit IALIGN semantics and predictable PC increments.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/riscv64/interruptedmemory.S`
- **Purpose:** Stress memory accesses while frequent timer interrupts occur; includes UART progress output.
- **Important symbols/config:**
  - Sets direct `mtvec`, configures `mtimecmp`/`mtime` MMIO.
  - Enables machine timer interrupts (`mie.MTIE`, `mstatus.MIE`).
  - Polling loop does repeated `ld/sd` on `semiargs`.
  - Uses goldfish RTC (`0x01010000` region) for ~30s runtime window.
  - Trap handler re-arms timer (`mtime + 100`) then `mret`.
- **Dependencies:** `virt` memory map (CLINT, UART, RTC), semihosting for final exit.
- **Integration role:** Plugin-facing/system stress case for interrupted memory activity.
- **Risks:** Timing is approximate and host-speed dependent; MMIO address assumptions are machine-specific.
- **Study notes:** Useful for reproducing race-like behavior in instrumentation/plugins.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/riscv64/issue1060.S`
- **Purpose:** Regression for illegal-instruction trap metadata consistency (`mepc`/`mtval`).
- **Important symbols/config:**
  - Executes several known-illegal instructions (`csrw time`, custom opcodes, `csrw cycle`).
  - Trap handler compares faulting instruction word at `mepc` with `mtval`.
  - On match, advances `mepc += 4` and continues; mismatch fails.
  - Semihosting exit code in `a0`.
- **Dependencies:** Correct QEMU exception reporting for illegal instructions.
- **Integration role:** Direct check for bug tracked as issue 1060 behavior.
- **Risks:** Assumes 4-byte instruction width due to `norvc`; would differ with compressed code.
- **Study notes:** Minimal but high-signal trap-state validator.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/riscv64/noexec.c`
- **Purpose:** RISC-V adapter for generic NX (no-execute) fault behavior tests.
- **Important symbols/config:**
  - Includes shared harness `../multiarch/noexec.c.inc`.
  - Arch hooks: `arch_mcontext_pc`, `arch_mcontext_arg`, `arch_flush`.
  - Inline asm labels `noexec_1/noexec_2/noexec_end` create tiny code payload.
  - Test matrix covers fallthrough/jump and page-crossing variants with expected signal/PC/arg offsets.
- **Dependencies:** POSIX signal/mcontext layout (`REG_PC`, `REG_A0`), cache flush builtin.
- **Integration role:** Validates instruction fetch protection and fault context reporting on riscv64.
- **Risks:** `mcontext_t` field names are libc/ABI-specific; brittle across environments.
- **Study notes:** `page_ofs`/`entry_ofs` cases are key for boundary-crossing NX correctness.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/riscv64/semicall.h`
- **Purpose:** Helper for issuing RISC-V semihosting calls from C.
- **Important symbols/config:**
  - `__semi_call(type, arg0)` places args in `a0/a1`.
  - Uses canonical semihosting trap sequence around `ebreak` with `norvc` and 16-byte alignment.
- **Dependencies:** QEMU semihosting trap decoder expectations.
- **Integration role:** Shared primitive for semihosting-based tests.
- **Risks:** Inline asm/register constraints are compiler-sensitive; sequence must stay exact.
- **Study notes:** Mirrors assembly-only tests’ exit path.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/riscv64/semihost.ld`
- **Purpose:** Linker script for bare-metal semihosting test binaries on `virt`.
- **Important symbols/config:**
  - `ENTRY(_start)`.
  - Places `.text` at `0x80000000` (virt RAM base).
  - Aligns writable sections to 2 MiB boundary before `.data`.
- **Dependencies:** QEMU `virt` RAM layout and loader expectations.
- **Integration role:** Ensures deterministic memory placement for system-mode assembly tests.
- **Risks:** Hard-coded base/section layout may not fit non-`virt` machines.
- **Study notes:** Section alignment can affect address-sensitive tests.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/riscv64/test-aes.c`
- **Purpose:** RISC-V AES instruction test backend plugged into shared AES test vectors.
- **Important symbols/config:**
  - Includes `../multiarch/test-aes-main.c.inc`.
  - Implements instruction wrappers via `.insn` for `aes64es`, `aesesm`, `aes64ds`, `aes64im`, `aes64dsm`.
  - Two functions intentionally return `false` (`test_MC`, `test_ISB_ISR_AK_IMC`) indicating unimplemented paths.
- **Dependencies:** CPU `zk` extension enabled at runtime.
- **Integration role:** ISA execution correctness checks for crypto ops in TCG.
- **Risks:** Unimplemented functions reduce coverage; inline opcode encoding errors are easy to miss.
- **Study notes:** Review expected behavior in shared include to understand which subtests are skipped vs required.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/riscv64/test-crc32.S`
- **Purpose:** Validate CRC32/CRC32C instruction execution and deterministic result chain.
- **Important symbols/config:**
  - Macros encode op variants via `.insn` (`b/h/w/d` and `c_*` forms).
  - Applies all ops sequentially to seed `0x34e24a2cd65650d4`.
  - Expects final value `0x68167e78`; semihosting exit pass/fail.
  - Trap handler advances `mepc` by 4 and returns.
- **Dependencies:** CPU property `xlrbr=true` in run target; semihosting.
- **Integration role:** Regression for newly supported bitmanip/CRC instruction family.
- **Risks:** If traps occur unexpectedly, handler skips instructions and may hide root cause.
- **Study notes:** Result is a compact end-to-end signature across all eight ops.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/riscv64/test-div.c`
- **Purpose:** Check architectural edge-case semantics of `div/rem` and `divu/remu`.
- **Important symbols/config:**
  - Table-driven signed/unsigned vectors include divide-by-zero and overflow (`LONG_MIN / -1`).
  - Inline asm executes real ISA ops; `assert` compares quotient/remainder.
- **Dependencies:** Compiler support for inline asm and C runtime assertions.
- **Integration role:** Basic arithmetic ISA conformance smoke test.
- **Risks:** `assert` behavior depends on not defining `NDEBUG`; type widths assume LP64 riscv64.
- **Study notes:** Good reference for mandated RISC-V div-by-zero return conventions.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/riscv64/test-fcvtmod.c`
- **Purpose:** Detailed differential test of standard `fcvt.w.d` vs extension `fcvtmod.w.d` and FP flags.
- **Important symbols/config:**
  - Defines fflags bits and helpers: `clear_fflags`, `get_fflags`, bitwise `fmv.d.x`.
  - `do_fcvtmod_w_d` uses raw `.insn` encoding for `fcvtmod`.
  - Large testcase table spans zero/subnormal/normal/NaN/Inf/boundary int32-overflow inputs.
  - On mismatch prints rich diagnostic decomposition (sign/exp/frac/derived exponent).
- **Dependencies:** `-march=rv64imafdc`, runtime `d=true,zfa=true`.
- **Integration role:** High-value validation for newer FP conversion semantics and exception flags.
- **Risks:** Comment typo (“without conversations”); expected values must track spec revisions closely.
- **Study notes:** Most informative file for debugging floating-point conversion regressions.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/riscv64/test-mepc-masking.S`
- **Purpose:** Regression for MEPC low-bit masking when writing vector-mode-like addresses.
- **Important symbols/config:**
  - Sets `mtvec` handler; writes `stvec = 0x80004001` (mode bits set).
  - Triggers illegal instruction to enter M-mode handler.
  - Writes `stvec` value into `mepc`, reads back, checks `mepc & 3 == 0` (with `norvc`/IALIGN=32).
  - Exits via semihosting with `a0` as result.
- **Dependencies:** Correct CSR masking behavior per RISC-V privilege spec.
- **Integration role:** Prevents regressions in CSR write sanitization logic.
- **Risks:** Test ties expected masking to no-compressed-instruction mode.
- **Study notes:** Focused single-bug reproducer; easy to bisect with.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/riscv64/test-noc.S`
- **Purpose:** Verify compressed instruction (`C`) disable behavior by provoking `SIGILL` then handling it.
- **Important symbols/config:**
  - Installs `rt_sigaction` handler `pass` for `SIGILL`.
  - Executes `.option rvc` instruction sequence; on illegal instruction handler sets success path.
  - Exits via `__NR_exit` syscall.
- **Dependencies:** Linux syscall ABI (`asm/unistd.h`), signal delivery semantics, run config `-cpu rv64,c=false`.
- **Integration role:** Ensures CPU `c` feature toggle is enforced in user-mode execution.
- **Risks:** Structure size/layout for `kernel_sigaction` is ABI-sensitive; syscall-only test bypasses libc safety nets.
- **Study notes:** Confirms feature gating rather than instruction functional correctness.

