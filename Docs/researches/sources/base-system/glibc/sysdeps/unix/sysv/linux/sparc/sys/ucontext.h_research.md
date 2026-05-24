# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sys/ucontext.h

Source group: `group-003199-dd875072a10c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sys/ptrace.h`

**Purpose**
- SPARC/Linux `ptrace` user-space API definitions for glibc: request enum values, compatibility aliases, and feature-gated request numbers.

**Important symbols/configuration**
- `enum __ptrace_request`: core operations (`PTRACE_TRACEME`, `PEEK*`, `POKE*`, `CONT`, `KILL`, `SINGLESTEP`, `ATTACH`, `DETACH`, `SYSCALL`, modern `0x420*` ops).
- Dual naming compatibility: `PT_*` aliases map to `PTRACE_*`.
- Architecture-width splits via `__WORDSIZE`:
  - 32-bit: `PTRACE_GETREGS/SETREGS` = 12/13, FP regs = 14/15.
  - 64-bit: `PTRACE_GETREGS/SETREGS` = 22/23, FP regs = 25/26.
- Legacy-kernel namespace workaround: leading `#undef` for conflicting macro names.
- Includes shared option/event constants via `<bits/ptrace-shared.h>`.

**Dependencies**
- `<features.h>`, `<bits/types.h>`, `<bits/wordsize.h>`, `<bits/ptrace-shared.h>`.
- Kernel ABI numbering expectations for SPARC ptrace requests.

**Integration role**
- Provides libc-exposed constants that debuggers/tracers (`gdb`, `strace`-style tools, runtime debuggers) compile against on SPARC.

**Risks**
- Wrong `__WORDSIZE` path gives incorrect request numbers and breaks tracing.
- Self-referential alias macros like `#define PTRACE_WRITEDATA PTRACE_WRITEDATA` are intentional compatibility artifacts but can confuse static analysis.
- Heavy backward-compatibility layering increases chance of subtle macro collisions.

**Study notes**
- Key learning point: SPARC has non-uniform ptrace request numbering across 32/64-bit; do not assume generic Linux values.
- Cross-check with kernel headers when validating new ptrace features.

---

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sys/trap.h`

**Purpose**
- Thin wrapper to expose Linux/SPARC trap definitions through libc include path.

**Important symbols/configuration**
- Only includes `<asm/traps.h>` under include guard `_SYS_TRAP_H`.

**Dependencies**
- Kernel UAPI header availability and content (`asm/traps.h`).

**Integration role**
- Keeps trap constants sourced directly from kernel ABI rather than duplicating in glibc.

**Risks**
- Build/runtime header skew if kernel headers and libc expectations diverge.
- Minimal wrapper means no libc-side normalization.

**Study notes**
- This file is intentionally trivial; meaningful semantics live in kernel headers.

---

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sys/ucontext.h`

**Purpose**
- Defines SPARC `ucontext_t`/`mcontext_t` and register/FPU/window layouts used by signal handling, context switching APIs, and low-level runtime tooling.

**Important symbols/configuration**
- Name-mangling macro `__ctx(fld)` depends on `__USE_MISC` (public vs `__`-prefixed field names).
- Strong `__WORDSIZE` bifurcation:
  - 64-bit branch: `mc_*` types (`mc_gregset_t`, `mc_fpu_t`, 64-bit `ucontext_t` layout).
  - 32-bit branch: classic `gregset_t`, `gwindows_t`, `fpregset_t`, `xrs_t`, `mcontext_t`, `ucontext_t`.
- Register index constants (`REG_*`, plus `REG_ASI`, `REG_FPRS` on 64-bit).
- ABI sizing constants: `__NGREG` (21 on 64-bit, 19 on 32-bit), `__SPARC_MAXREGWINDOW` (31), `MAXFPQ`.
- Extra state marker `XRS_ID` for optional extended register state in 32-bit path.

**Dependencies**
- `<features.h>`, `<bits/types/sigset_t.h>`, `<bits/types/stack_t.h>`, `<bits/wordsize.h>`.
- SPARC ABI contracts for register window/FPU queue representation.

**Integration role**
- Core ABI contract between kernel-delivered signal frames and user code (`sigaction` handlers, unwinding, green-thread/coroutine machinery, debuggers).

**Risks**
- ABI fragility: field order/size mistakes would break signal context interpretation.
- 32/64 layout divergence makes cross-arch assumptions unsafe.
- `__USE_MISC` changes visible field identifiers, impacting source compatibility for strict vs misc-feature builds.
- Comment typo `__WORDISIZE` (in comment only) may mislead but does not affect code.

**Study notes**
- Treat this header as ABI-locked data-layout spec, not an implementation convenience header.
- For tooling, prefer symbolic `REG_*`/`NGREG` constants over hard-coded indices.

---

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/sys/user.h`

**Purpose**
- Defines legacy SunOS-compatible user/core-dump structures for SPARC (`struct user`, register/FPU substructures).

**Important symbols/configuration**
- Legacy structs: `sunos_regs`, `sunos_fpqueue`, `sunos_fp`, `sunos_fpu`.
- Core header layout: `struct user` with `uexec` bitfields and memory/text/data metadata.
- Constants: `NBPG` (`0x2000`), `UPAGES` (`1`), `SUNOS_CORE_MAGIC` (`0x080456`).

**Dependencies**
- `<stddef.h>` for `size_t`.
- Historical SunOS core format expectations.

**Integration role**
- Compatibility surface for tools parsing old SunOS-style SPARC core files or expecting historical `sys/user.h` types.

**Risks**
- Bitfields in `uexec` can be compiler/ABI-sensitive; portability is limited.
- Legacy format may be stale for modern Linux core handling; misuse in new code is risky.
- Fixed-size fields (`u_comm[17]`, 32-bit ints) encode historical constraints.

**Study notes**
- This is primarily a compatibility header, not the primary modern Linux process/core ABI interface.
- If building new diagnostics tooling, confirm whether ELF core notes supersede these structures for the target workflow.

