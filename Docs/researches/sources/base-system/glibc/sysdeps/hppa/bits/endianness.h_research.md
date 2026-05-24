# Research: sources/base-system/glibc/sysdeps/hppa/bits/endianness.h

Source group: `group-002696-9e0ee60ceb5a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/hppa/bits/endianness.h`

**Purpose**
Defines HPPA-specific byte order for glibc internals: HP-PA is fixed as big-endian.

**Important symbols / configuration**
- Include guard: `_BITS_ENDIANNESS_H`
- Direct-include protection: requires `_BITS_ENDIAN_H` (must come via `<endian.h>`)
- Macro definition:
  - `__BYTE_ORDER` = `__BIG_ENDIAN`

**Dependencies**
- Relies on endian macro namespace from `<endian.h>` / related bits headers (`_BITS_ENDIAN_H`, `__BIG_ENDIAN`).

**Integration role**
- Architecture override used by generic libc code that branches on `__BYTE_ORDER`.
- Ensures compile-time endianness correctness for HPPA-target builds.

**Risks**
- Wrong include path (including this file directly) intentionally errors.
- Any mismatch with actual target ABI would break data layout assumptions globally; this file is a single-source truth for HPPA endianness.

**Study notes**
- Minimal but high-impact header: one macro controls many serialization/ABI-sensitive code paths.
- Good example of glibc’s `bits/` pattern: arch detail exposed only through public umbrella headers.

---

## FILE: `sources/base-system/glibc/sysdeps/hppa/bits/link.h`

**Purpose**
Declares HPPA-specific runtime linker auditing ABI types and PLT hook function prototypes for `<link.h>`.

**Important symbols / configuration**
- Direct-include protection: requires `_LINK_H` (must come via `<link.h>`).
- Types:
  - `La_hppa_regs`: captured register state on PLT entry (`lr_reg[4]`, `lr_fpreg[4]`, `lr_sp`, `lr_ra`)
  - `La_hppa_retval`: return-value register payload on PLT exit (`lrv_r28`, `lrv_r29`, `lr_fr4`)
- Auditing hook prototypes:
  - `la_hppa_gnu_pltenter(...) -> Elf32_Addr`
  - `la_hppa_gnu_pltexit(...) -> unsigned int`
- Uses `__BEGIN_DECLS` / `__END_DECLS` for C++-safe linkage.

**Dependencies**
- Depends on `<link.h>` context for `_LINK_H` and ELF types (`Elf32_Sym`, `Elf32_Addr`).
- Uses fixed-width and pointer-sized types (`uint32_t`, `uintptr_t`).

**Integration role**
- Part of glibc’s `LD_AUDIT`/rtld audit interface on HPPA.
- Defines exact register/retval ABI contract between dynamic linker and audit modules during PLT interception.

**Risks**
- Struct layout/type width is ABI-critical; any drift breaks audit modules.
- HPPA definitions are ELF32-specific (`Elf32_*`), so assumptions must stay aligned with target ABI model.
- Hook implementers must respect calling convention/register semantics to avoid subtle runtime corruption.

**Study notes**
- Compare with other arch `bits/link.h` files to see per-architecture audit ABI variation.
- Key for understanding how glibc exposes dynamic-link tracing/instrumentation hooks.

---

## FILE: `sources/base-system/glibc/sysdeps/hppa/bits/setjmp.h`

**Purpose**
Defines HPPA machine-dependent `__jmp_buf` storage layout used by `setjmp`/`longjmp`.

**Important symbols / configuration**
- Include guard: `_BITS_SETJMP_H`
- Direct-include protection: only valid via `<setjmp.h>` or `<pthread.h>` (`_SETJMP_H` / `_PTHREAD_H`)
- Non-assembly definition (`#ifndef _ASM`) of:
  - `typedef union __jmp_buf_internal_tag ... __jmp_buf[1];`
- ABI-documented layout:
  - 20 x 32-bit GPR slots with explicit padding and named saved registers (`r3`, `r4-r18`, `r19`, `r27`, `r30` as stack pointer, `r2` as return pointer)
  - 10 x 64-bit FPR slots (`fr12-fr21`)
  - Total size requirement: 168 bytes
  - Legacy `double __align[21]` member for alignment compatibility

**Dependencies**
- Consumed by higher-level `setjmp`/`pthread` interfaces; tied to HPPA calling convention and callee-saved register rules.

**Integration role**
- Core ABI boundary for non-local jumps and context save/restore.
- Must match assembly/runtime implementations exactly for correctness across libc and user code.

**Risks**
- Any field/order/size change risks ABI breakage and runtime crashes.
- Typo in comment (`stcack pointer`) is documentation-only but worth noting for readers.
- Union-based legacy alignment implies compatibility constraints with older binaries/toolchains.

**Study notes**
- This is a canonical “layout is contract” header: comments effectively specify ABI.
- Verify against HPPA setjmp/longjmp assembly sources when auditing behavior or debugging context corruption.

