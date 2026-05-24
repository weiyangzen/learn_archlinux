# Research: sources/base-system/glibc/sysdeps/unix/arm/sysdep.h

Source group: `group-003047-1cb57e552787`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/unix/arm/sysdep.S`

**Purpose**
- ARM assembly implementation of `__syscall_error`, the common slow path used when a syscall wrapper returns an error.
- Normalizes kernel error values and stores `errno` in the correct location (TLS for libc, private slot for rtld).

**Important symbols / configuration**
- `__syscall_error` / `END(__syscall_error)`: exported error-handler routine.
- `EWOULDBLOCK_sys` vs `EAGAIN`: optional translation block ensures libc-visible `EWOULDBLOCK == EAGAIN`.
- Build/runtime conditionals:
  - `IS_IN(rtld)` selects dynamic loader vs normal libc behavior.
  - `RTLD_PRIVATE_ERRNO` selects rtld private errno storage path.
  - `__thumb__` selects Thumb-specific PC-relative sequence.
- TLS/errno access details:
  - `GET_TLS(r2)` gets thread pointer base.
  - `errno(gottpoff)` relocation + `PC_OFS` computes TLS offset.
  - `LDST_PCREL(..., rtld_errno)` for non-TLS rtld-private errno.
- Return convention: sets `r0 = ~0` (`-1`) before `DO_RET(...)`.

**Dependencies**
- Headers/macros: `sysdep.h`, `errno.h`, `tls.h`, and `dl-sysdep.h` (when `IS_IN(rtld)`).
- Relies heavily on architecture/ABI macros defined elsewhere (`GET_TLS`, `DO_RET`, `LDST_PCREL`, `C_SYMBOL_NAME`).

**Integration role**
- Sits at syscall ABI boundary for ARM glibc.
- Ensures syscall wrappers present POSIX/libc semantics (`-1` return + `errno` side effect), independent of kernel/internal errno numeric quirks.

**Risks / sharp edges**
- PC-relative/TLS relocation math is architecture- and mode-sensitive (ARM vs Thumb); subtle breakage possible if macro contracts change.
- Divergence between rtld and non-rtld paths can cause inconsistent errno handling if config is wrong.
- Hard failure on unsupported non-TLS loader case (`#error`) indicates strict assumptions.

**Study notes**
- Trace macro definitions in `sysdeps/arm/sysdep.h`, `sysdeps/unix/sysdep.h`, and TLS ABI headers to fully understand addressing sequence.
- Verify how syscall stubs branch here (call sites) to confirm register conventions (`r0` carries errno code on entry).

---

## FILE: `sources/base-system/glibc/sysdeps/unix/arm/sysdep.h`

**Purpose**
- Thin ARM+Unix sysdep glue header to make shared `sysdeps/unix/` assembler sources build on ARM without per-file ARM rewrites.

**Important symbols / configuration**
- Includes generic Unix and ARM sysdep layers:
  - `<sysdeps/unix/sysdep.h>`
  - `<sysdeps/arm/sysdep.h>`
- Assembler-only compatibility aliases:
  - `ret -> DO_RET(r14)`
  - `MOVE(a,b) -> mov b,a`

**Dependencies**
- Depends on both generic Unix syscall macro framework and ARM-specific low-level macro definitions.

**Integration role**
- Compatibility shim at include boundary, letting common assembly sources use generic helper names while mapping to ARM calling/return conventions.

**Risks / sharp edges**
- Macro indirection can hide operand ordering subtleties (`MOVE(a,b)` maps to `mov b,a`).
- Any mismatch between generic expectations and ARM macro semantics will surface as assembler/runtime ABI bugs.

**Study notes**
- Compare with other architecture `sysdeps/unix/<arch>/sysdep.h` shims to understand portability pattern.
- Track where `ret`/`MOVE` are used in shared assembly to see why these aliases are required.

