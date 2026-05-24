# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/sys/ucontext.h

Source group: `group-003074-99ee04ea5310`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/sys/io.h`

**Purpose**
- Alpha/Linux architecture-specific `<sys/io.h>` interface for low-level port/MMIO and PCI config-space access from user space.
- Exposes privilege management (`ioperm`, `iopl`) plus Alpha-specific bus base helpers and protected PCI config read/write APIs.

**Important symbols / configuration**
- Privilege APIs: `ioperm(from,num,turn_on)`, `iopl(level)` (documented as root-required).
- Legacy Alpha bus helpers:
  - Dense/sparse base: `_bus_base`, `bus_base`, `_bus_base_sparse`, `bus_base_sparse`
  - HAE shift: `_hae_shift`, `hae_shift`
- Preferred multi-hose API:
  - `enum __pciconfig_iobase_which` (`IOBASE_*`)
  - `pciconfig_iobase(which,bus,dfn)`
- PCI config access with machine-check protection: `pciconfig_read`, `pciconfig_write`.
- Port I/O ops: `inb/inw/inl`, `outb/outw/outl`.
- Uses glibc declaration macros (`__BEGIN_DECLS`, `__THROW`) and `const` attributes on pure lookup helpers.

**Dependencies**
- Includes `<features.h>`.
- Relies on Linux Alpha kernel support for iopl/ioperm/pciconfig syscalls and Alpha PCI hose model.

**Integration role**
- Sits at the libc/kernel boundary for hardware-facing tooling and drivers-in-userspace scenarios on Alpha.
- Provides compatibility layer: older single-base helpers plus newer PCI hose-aware interface.

**Risks / caveats**
- Highly non-portable (Linux + Alpha specific behavior; comments explicitly note platform dependence).
- Misuse can cause privilege/security issues or hardware faults.
- Deprecated helper family may lead to incorrect assumptions on multi-hose systems if used instead of `pciconfig_iobase`.

**Study notes**
- Track call sites that still use `bus_base*`/`hae_shift` and evaluate migration to `pciconfig_iobase`.
- Verify error-handling expectations for `pciconfig_read/write` in consumers (partial/failed access paths).

---

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/sys/ucontext.h`

**Purpose**
- Defines Alpha/Linux `mcontext_t` and `ucontext_t` ABI-visible layouts used by signal handling and user-level context switching APIs.

**Important symbols / configuration**
- Feature-gated field naming via `__ctx(fld)`:
  - `__USE_MISC` exposes traditional names (`sc_pc`, `uc_flags`, etc.).
  - Otherwise fields are prefixed (`__sc_pc`, `__uc_flags`, etc.).
- Register types and counts:
  - `greg_t`, `gregset_t`, `__NGREG` (=33), optional `NGREG`.
  - `fpreg_t`, `fpregset_t`, `__NFPREG` (=32), optional `NFPREG`.
- `mcontext_t` mirrors Alpha `sigcontext`-style state:
  - integer regs, FP regs/control, trap args, FP trap metadata, stack-related fields.
- `ucontext_t` includes:
  - flags/link, legacy OSF sigmask field, stack, machine context, POSIX `sigset_t`.

**Dependencies**
- `<features.h>`, `<bits/types/sigset_t.h>`, `<bits/types/stack_t.h>`.
- Struct layout is tightly coupled to kernel signal frame conventions for Alpha.

**Integration role**
- Core ABI contract for `getcontext`/`setcontext`-style operations and signal trampoline/state restoration.
- Enables debuggers, runtimes, and exception/signal machinery to inspect/restore CPU context.

**Risks / caveats**
- Layout is ABI-critical; any field/order/type drift breaks binary compatibility.
- Dual naming (`__USE_MISC`) can confuse code expecting one namespace.
- Architecture-specific fields (OSF sigmask/trap metadata) reduce cross-arch code portability.

**Study notes**
- Compare with Alpha kernel `sigcontext` definitions when validating ABI alignment.
- Audit downstream code for direct field access assumptions under different feature-test macro settings.

---

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/sys/user.h`

**Purpose**
- Exposes Alpha `struct user` and paging macros primarily for debugger/trace tooling and core-file interpretation.
- Header explicitly warns it is for `gdb/strace` use.

**Important symbols / configuration**
- `struct user` fields include:
  - `regs[EF_SIZE/8 + 32]` (integer + FP register storage)
  - text/data/stack sizes, segment start addresses
  - signal, register pointer (`u_ar0`), core-file magic, command name.
- Memory/page constants:
  - `PAGE_SHIFT`=13, `PAGE_SIZE`, `PAGE_MASK`, `NBPG`, `UPAGES`.
- Host address helper macros:
  - `HOST_TEXT_START_ADDR`, `HOST_DATA_START_ADDR`, `HOST_STACK_END_ADDR`.

**Dependencies**
- `<asm/reg.h>` (for `EF_SIZE`, register layout constants).
- `<stddef.h>` (for `size_t`).

**Integration role**
- Compatibility shim for userland tooling that parses Alpha process/core register and memory metadata.
- Not a general-purpose runtime API; targeted at ptrace/core-debug ecosystems.

**Risks / caveats**
- Tooling-only contract; reuse in application logic is discouraged and brittle.
- Kernel header coupling (`asm/reg.h`) can introduce version-fragility.
- Hardcoded page geometry assumptions are Alpha-specific.

**Study notes**
- When investigating debugger/core issues, validate `struct user` expectations against kernel/core-dump format in the deployed environment.
- Treat this header as ABI glue, not as a stable portable interface.

