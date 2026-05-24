# Research: sources/base-system/glibc/sysdeps/m68k/sys/ucontext.h

Source group: `group-002783-ceef04c32242`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/m68k/sys/ucontext.h`

**Purpose**
Defines the m68k-specific user-space context ABI surface for glibc (`ucontext_t`, `mcontext_t`, register sets) used by context-switching/signal context APIs in a System V-compatible layout.

**Important symbols / configuration**
- `greg_t` = `int`; `gregset_t` = `greg_t[18]` (`__NGREG`, optionally `NGREG` under `__USE_MISC`).
- Register index enum (under `__USE_MISC`): `R_D0..R_D7`, `R_A0..R_A7`, aliases `R_SP = 15`, plus `R_PC = 16`, `R_PS = 17`.
- `fpregset_t` (also `__USE_MISC`-gated): FPU control/status/address fields and `f_fpregs[8][3]`.
- `__ctx(fld)` macro toggles field naming:
  - `__USE_MISC`: public names like `version`, `gregs`, `uc_flags`
  - otherwise: internal-prefixed names like `__version`, `__gregs`, `__uc_flags`
- `mcontext_t`: contains `version` + general registers.
- `MCONTEXT_VERSION` = `1` (`__USE_MISC` only).
- `ucontext_t`: flags, link, signal mask, stack, machine context, plus `__glibc_reserved1[201]` padding/reserved area.

**Dependencies**
- `<features.h>` for feature-test macro behavior (`__USE_MISC`).
- `<bits/types/sigset_t.h>` and `<bits/types/stack_t.h>` for embedded `sigset_t` and `stack_t`.
- Relies on m68k ABI register ordering and fixed struct layout expectations.

**Integration role**
- Arch-specific backend for generic `<sys/ucontext.h>` behavior on m68k.
- Consumed by signal handling and user-level context management code that reads/writes CPU state via `ucontext_t`.
- Provides stable register numbering contract for debuggers, unwinders, and low-level runtime components that interpret `gregset_t`.

**Risks / sharp edges**
- ABI fragility: changing enum order, counts, or struct layout breaks binary compatibility.
- Feature macro mismatch (`__USE_MISC`) changes visible field names/macros and can break source-level assumptions.
- `fpregset_t` exists but is not embedded in `mcontext_t` here; consumers must not assume floating-point state is directly present in this structure.
- Large reserved tail implies forward-compatibility space but also encourages unsafe assumptions if code treats it as usable storage.

**Study notes**
- Compare with other arch `sys/ucontext.h` variants to see which state is mandatory vs arch-optional.
- Track how `MCONTEXT_VERSION` is checked/used in m68k signal trampoline or restore paths.
- Verify where `gregset_t` indices are consumed to confirm `R_SP` aliasing behavior and PC/PS extraction logic.

