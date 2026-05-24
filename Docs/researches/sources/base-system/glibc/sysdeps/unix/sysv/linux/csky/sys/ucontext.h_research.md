# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/csky/sys/ucontext.h

Source group: `group-003089-4ef2436e8631`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/csky/sys/cachectl.h`

**Purpose**
- C-SKY-specific glibc public header for cache control/flush API exposure on Linux.
- Bridges user-space to kernel-defined cache operation flags.

**Important symbols / configuration**
- Include guard: `_SYS_CACHECTL_H`.
- Includes `<asm/cachectl.h>` to import kernel op-bit constants.
- Declares `int cacheflush(void *__addr, const int __nbytes, const int __op) __THROW;` only under `__USE_MISC`.
- Uses `__BEGIN_DECLS` / `__END_DECLS` for C++ compatibility.

**Dependencies**
- `<features.h>` for feature-test macros and declaration helpers.
- Linux kernel UAPI header `<asm/cachectl.h>` for operation definitions.

**Integration role**
- Part of the C-SKY sysdeps layer in glibc, exposing a Linux/arch-specific interface consistently through libc headers.
- Tied to feature-test macro policy (`__USE_MISC`) rather than always-on POSIX surface.

**Risks**
- ABI/API availability depends on feature macros; callers may miss declaration without proper defines.
- Semantic dependency on kernel header values; mismatch between libc headers and kernel UAPI could cause incorrect op usage.
- Arch-specific API reduces portability of callers.

**Study notes**
- Verify where `cacheflush` is implemented in C-SKY sysdeps and how syscall mapping/error handling is done.
- Check which feature-test macros enable `__USE_MISC` in build contexts using this API.

---

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/csky/sys/ucontext.h`

**Purpose**
- Defines C-SKY architecture layout for user context structures (`ucontext_t` family), used by signal handling/context save-restore paths.

**Important symbols / configuration**
- Include guard: `_SYS_UCONTEXT_H`.
- Core types:
  - `gregset_t`: general register snapshot (TLS/LR/PC/SR/USP, argument regs, GPR arrays, HI/LO, reserved slot).
  - `fpregset_t`: vector/fp state (`__vr[64]`, control/status/id fields, reserved).
  - `mcontext_t`: aggregate of `gregset_t` + `fpregset_t`.
  - `ucontext_t`: user-level context (`__uc_flags`, `uc_link`, `uc_stack`, `uc_mcontext`, `uc_sigmask`).
- Comments document ABI register mapping differences (ABIv1 vs ABIv2) and register ranges.
- `#undef __ctx` cleanup at end.

**Dependencies**
- `<features.h>`.
- `<bits/types/sigset_t.h>` and `<bits/types/stack_t.h>` for signal mask and alternate stack types.

**Integration role**
- Architecture contract between kernel-delivered context and libc-visible types for signal frames, `getcontext`/`setcontext`-style consumers, debuggers/tools relying on libc headers.
- Encodes C-SKY register conventions into stable user-space structs.

**Risks**
- Struct layout is ABI-critical; field order/size changes would break binary compatibility.
- ABI version comments imply potential confusion for tooling if assumptions about argument register mapping are wrong.
- Reserved fields suggest forward-compat space; misuse by external code could cause future incompatibility.

**Study notes**
- Cross-check against kernel signal frame/register definitions for exact alignment/padding expectations.
- Inspect other C-SKY sysdeps files for how these fields are populated/restored in signal/context routines.

---

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/csky/sys/user.h`

**Purpose**
- Placeholder/stub `sys/user.h` for C-SKY in glibc.
- Explicitly notes C-SKY GDB does not use this header and ptrace can use kernel `pt_regs` directly.

**Important symbols / configuration**
- Include guard only: `_SYS_USER_H`.
- No structs, typedefs, or declarations.

**Dependencies**
- None beyond standard preprocessing.

**Integration role**
- Satisfies expected header presence in libc include tree without defining legacy/user-reg structures for this arch.

**Risks**
- Code expecting `sys/user.h` contents from other architectures will find an empty header on C-SKY.
- Potential portability pitfall for low-level tooling that incorrectly assumes non-empty `sys/user.h`.

**Study notes**
- If ptrace/debug tooling support is needed, examine kernel headers (`pt_regs` paths) rather than libc `sys/user.h`.
- Compare with other arch `sys/user.h` implementations to identify what compatibility surface is intentionally omitted here.

