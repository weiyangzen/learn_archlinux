# Research: sources/virtualization-containers/qemu/tests/tcg/mips/Makefile.target

Source group: `group-036930-bcf262d3f07c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/Makefile.target`

**Purpose**
- Defines how MIPS TCG tests are discovered/built when included from the parent `tests/tcg/Makefile.target`.
- Registers a single test binary (`hello-mips`) for non-64-bit MIPS targets.

**Important symbols/configuration**
- `MIPS_SRC=$(SRC_PATH)/tests/tcg/mips`: canonical source directory for this test set.
- `VPATH += $(MIPS_SRC)`: allows make to locate sources in that directory.
- `ifeq ($(findstring 64,$(TARGET_NAME)),)`: gate so `hello-mips` is only built for 32-bit targets.
- `MIPS_TESTS=hello-mips` then `TESTS += $(MIPS_TESTS)`: integrates into global test list.
- Per-target flags:
  - `CFLAGS += -mno-abicalls -fno-PIC -fno-stack-protector -mabi=32`
  - `LDFLAGS += -nostdlib`

**Dependencies**
- Relies on parent TCG make infrastructure (`SRC_PATH`, `TARGET_NAME`, `TESTS`).
- Relies on toolchain support for explicit MIPS o32/no-runtime/no-PIC compilation.

**Integration role**
- Minimal architecture-specific hook that wires one bare-metal-like Linux syscall test into QEMU TCG test runs for 32-bit MIPS.

**Risks**
- Target gating is string-based (`findstring 64`), so unusual target naming could misclassify.
- `-nostdlib` and custom entry assumptions make it sensitive to linker/entry conventions.
- Hardcoded ABI choice (`-mabi=32`) intentionally excludes n32/n64.

**Study notes**
- This file is the policy layer (what gets built, for which target, with what ABI/runtime constraints).
- Read together with `hello-mips.c` to see why these flags are required.

---

### FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/README`

**Purpose**
- Brief human-readable description of MIPS test contents.

**Important symbols/configuration**
- Names only one test: `hello-mips`.
- Describes it as inline assembly + syscall-based hello world.

**Dependencies**
- Documentation-only; no build/runtime behavior.

**Integration role**
- Signals test intent: validating syscall/ABI behavior at a very low level, not libc behavior.

**Risks**
- Extremely terse; does not document ABI restriction or 32-bit-only gating found in Makefile.

**Study notes**
- Use as a high-level pointer, but depend on Makefile/source for actual constraints and mechanics.

---

### FILE: `sources/virtualization-containers/qemu/tests/tcg/mips/hello-mips.c`

**Purpose**
- Implements a minimal MIPS o32 Linux userspace program without libc/startfiles.
- Exercises raw syscall path (`write`, `exit`) via inline assembly.

**Important symbols/configuration**
- Syscall constants:
  - `__NR_SYSCALL_BASE 4000`
  - `__NR_exit (__NR_SYSCALL_BASE+1)`
  - `__NR_write (__NR_SYSCALL_BASE+4)`
- `exit1(int status)`: loads syscall number into `$2` and issues `syscall`.
- `write(int fd, const char *buf, int len)`: sets args in `$4-$6`, performs syscall, returns `$2`.
- `void __start(void)`: custom entrypoint; writes `"Hello, World!\n"` then exits.
- Inline asm uses `.set noreorder`, explicit register bindings (`asm("$4")`, etc.), and clobber lists.
- Embedded compile example matches Makefile flags (`-nostdlib`, `-mno-abicalls`, `-fno-PIC`, `-mabi=32`).

**Dependencies**
- Depends on Linux MIPS o32 syscall numbering and calling convention.
- Depends on compiler honoring fixed-register variables and inline asm constraints.
- Depends on linker/runtime using `__start` as entry under test build setup.

**Integration role**
- Acts as a smoke test for QEMU TCG MIPS syscall execution and register/ABI handling under a stripped runtime environment.

**Risks**
- ABI-fragile: tied to o32 and specific syscall base assumptions.
- The `write` wrapper ignores error signaling (`__a3`) in active code path; test focuses on happy path only.
- No libc safety nets; any calling convention mismatch fails hard.
- Naming `write`/`__start` is intentional here but non-portable outside this narrow test harness.

**Study notes**
- Good reference for bare syscall invocation on MIPS o32.
- Useful for isolating emulator vs. libc/toolchain issues: if this fails, problem is likely ABI/syscall/emulation path rather than standard runtime layers.

