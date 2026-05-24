# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/loongarch/sys/ucontext.h

Source group: `group-003103-f7e3d3747748`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/loongarch/sys/ucontext.h`

**Purpose**
- Defines LoongArch user-space execution context types for glibc on Linux: machine context (`mcontext_t`) and full user context (`ucontext_t`).
- Supports context capture/restore flows used by signal handling and user-level context APIs.

**Important symbols / configuration**
- `__USE_MISC` gate:
  - Exposes register-count/constants and legacy-style general register types only when misc extensions are enabled.
  - `LARCH_NGREG`, register index macros (`LARCH_REG_RA`, `..._SP`, `..._A0`, etc.).
  - `greg_t` and `gregset_t[32]`.
- `mcontext_t`:
  - `__pc` (program counter), `__gregs[32]`, `__flags`.
  - `__extcontext[0]` aligned to 16 bytes: extension area placeholder with strict alignment.
- `ucontext_t`:
  - `__uc_flags`, `uc_link`, `uc_stack`, `uc_sigmask`, `uc_mcontext`.
- Header warning states interface instability (“messed up and may need to be broken to be fixed”).

**Dependencies**
- `<features.h>` for feature-test macro behavior (`__USE_MISC`).
- `<bits/types/sigset_t.h>` and `<bits/types/stack_t.h>` for signal mask and stack types.

**Integration role**
- Architecture-specific ABI surface for LoongArch context structures under glibc’s Linux sysdeps.
- Bridges generic user APIs and LoongArch register/state layout expected by kernel/glibc signal/context machinery.

**Risks**
- Explicit upstream warning indicates potential future ABI/interface adjustments.
- Layout/alignment sensitivity (`__extcontext` alignment, fixed register array sizes) makes binary compatibility and tooling assumptions fragile.
- Conditional exposure under `__USE_MISC` can cause portability mismatches if feature macros differ.

**Study notes**
- Track how this maps to kernel `ucontext`/signal frame definitions for LoongArch.
- Verify consumer code avoids relying on non-guaranteed internals (`__*` fields, extension tail layout).
- Check glibc release notes for any announced break/fix related to this header.

---

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/loongarch/sys/user.h`

**Purpose**
- Declares LoongArch register snapshot structs used in Linux user/debug interfaces:
  - `user_regs_struct` (GPR + special registers).
  - `user_fp_struct` (floating-point state).

**Important symbols / configuration**
- `struct user_regs_struct`:
  - `regs[32]` main registers.
  - Specials: `orig_a0`, `csr_era`, `csr_badv`.
  - `reserved[10]` for padding/forward compatibility.
- `struct user_fp_struct`:
  - `fpr[32]`, `fcc`, `fcsr`.
- Uses fixed-width integer types (`uint64_t`, `uint32_t`) for stable field sizes.

**Dependencies**
- `<stdint.h>` only.

**Integration role**
- Provides canonical LoongArch register container shapes for ptrace/core-dump/debug-adjacent user-space interactions in glibc headers.
- Complements `ucontext` definitions by representing raw register sets in debugging/introspection scenarios.

**Risks**
- Direct consumers must treat `reserved[]` as opaque; repurposing may occur.
- Any mismatch with kernel-side definitions would break debugger/profiler assumptions.
- Architecture-specific naming (`csr_*`, `orig_a0`) limits cross-arch generic code unless abstracted.

**Study notes**
- Compare with LoongArch kernel UAPI equivalents to confirm one-to-one field semantics.
- Confirm how tooling (debuggers, crash analyzers) maps CSR fields (`csr_era`, `csr_badv`) to fault context.
- Keep architecture abstraction layers around these structs to avoid hard-coding LoongArch-only details.

