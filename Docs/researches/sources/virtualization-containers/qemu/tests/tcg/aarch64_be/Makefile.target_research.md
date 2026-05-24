# Research: sources/virtualization-containers/qemu/tests/tcg/aarch64_be/Makefile.target

Source group: `group-036912-019cac71e58d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/aarch64_be/Makefile.target`

- **Purpose**
  - Defines a minimal TCG test build setup for AArch64 big-endian (`aarch64_be`) C tests, explicitly targeting freestanding/no-libc binaries.

- **Important symbols / configuration**
  - `AARCH64BE_SRC=$(SRC_PATH)/tests/tcg/aarch64_be`: source directory anchor.
  - `VPATH += $(AARCH64BE_SRC)`: lets make locate sources in that directory.
  - `AARCH64BE_TEST_SRCS=$(notdir $(wildcard $(AARCH64BE_SRC)/*.c))`: auto-discovers `.c` tests.
  - `AARCH64BE_TESTS=$(AARCH64BE_TEST_SRCS:.c=)`: test binary names from source names.
  - `CFLAGS +=-mbig-endian -ffreestanding`: forces BE codegen and freestanding mode.
  - `LDFLAGS +=-nostdlib`: avoids standard runtime/libc linkage.
  - `TESTS += $(AARCH64BE_TESTS)`: exports discovered tests into the broader test harness list.

- **Dependencies**
  - GNU make functions (`wildcard`, `notdir`, substitution refs).
  - Parent test infrastructure providing `SRC_PATH`, `TESTS`, compiler/linker rules.

- **Integration role**
  - Hooks this BE-specific directory into QEMU TCG test discovery/build without requiring libc/toolchain runtime support.

- **Risks / caveats**
  - Assumes toolchain supports `-mbig-endian` for AArch64.
  - `-ffreestanding -nostdlib` means tests must provide their own entry/syscall/runtime behavior.
  - Auto-discovery may pull unintended `.c` files if directory content changes.

- **Study notes**
  - This file documents a deliberate “minimal viable BE test” strategy due to missing big-endian libc availability.

---

## FILE: `sources/virtualization-containers/qemu/tests/tcg/aarch64_be/hello.c`

- **Purpose**
  - Minimal “Hello World” for AArch64 BE using direct Linux syscalls, avoiding libc entirely.

- **Important symbols / behavior**
  - Syscall numbers:
    - `__NR_write 64`
    - `__NR_exit 93`
  - `write(int fd, char *buf, int len)`: loads `x0/x1/x2/x8`, issues `svc #0`, returns `len`.
  - `exit(int ret)`: loads `x0/x8`, issues `svc #0`, then `__builtin_unreachable()`.
  - `_start(void)`: custom process entry point; writes `"Hello World\n"` then exits `0`.

- **Dependencies**
  - AArch64 calling/syscall ABI (register usage and `svc` trap).
  - Freestanding build/link settings from `Makefile.target` (`-ffreestanding`, `-nostdlib`).
  - Linux syscall interface (numbering assumed by target environment).

- **Integration role**
  - Serves as a sanity test artifact for BE execution path under TCG, validating basic syscall/trap handling and BE-targeted code generation.

- **Risks / caveats**
  - Hardcoded syscall numbers/ABI are OS/arch-specific.
  - Inline asm has no clobber list and ignores kernel return value/error conventions.
  - `write` signature uses non-`const` buffer pointer and `int` sizes; minimalistic, not robust.
  - `_start` bypasses CRT initialization by design.

- **Study notes**
  - Good reference pattern for freestanding syscall-only test programs: explicit `_start`, manual register binding, no libc assumptions.

