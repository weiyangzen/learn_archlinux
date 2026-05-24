# Research: sources/base-system/glibc/sysdeps/mips/sys/ucontext.h

Source group: `group-002838-b57f6ecb6591`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/mips/sys/asm.h`

**Purpose**
- Central MIPS assembly portability header for glibc: abstracts ABI/ISA differences into macros for function prologues/epilogues, GP/PIC handling, register/pointer width ops, and instruction availability.

**Important symbols/configuration**
- ABI width/config: `PTR`, `PTRSIZE`, `PTRLOG`, `SZREG`, `ALSZ`, `ALMASK`, `NARGSAVE`.
- Function wrappers: `LEAF`, `NESTED`, `END`, `EXPORT`, `ABS`.
- PIC/GP setup split by ABI:
  - O32 path: `CPLOAD`, `CPRESTORE`, `SETUP_GP`, `SETUP_GPX*`, `SAVE_GP`.
  - N32/N64 path: `SETUP_GP64`, `SETUP_GPX64*`, `RESTORE_GP64`, `USE_ALT_CP`.
- Type-width op families: `REG_*`, `INT_*`, `LONG_*`, `PTR_*`.
- ISA-conditional instruction wrappers: `PREF/PREFX`, `MOVN/MOVZ`, `MFC0/MTC0`.

**Dependencies**
- `<sgidefs.h>` for `_MIPS_SIM`, `_MIPS_ISA`, `_MIPS_SZINT`, `_MIPS_SZLONG`, `_MIPS_SZPTR`, ABI constants.

**Integration role**
- Included by MIPS asm sources to keep one source building across O32/N32/N64 and multiple ISA levels with consistent calling convention and instruction selection.

**Risks**
- Subtle ABI mismatch bugs if macro family (`PTR_*`, `LONG_*`, `REG_*`) is mixed incorrectly.
- GP/PIC prologue misuse can break dynamic linking/calls.
- Some pseudo-ops (`subi`, `dsubi`) rely on assembler behavior; portability depends on toolchain.
- `MOVZ` macro in MIPS1 block appears to move `rd,rt` (not `rd,rs`), worth careful validation against intended semantics.

**Study notes**
- Read this as the compatibility contract for all handwritten MIPS asm in glibc.
- Pay special attention to O32 vs N32/N64 GP setup and stack/arg-save conventions.

---

### `sources/base-system/glibc/sysdeps/mips/sys/fpregdef.h`

**Purpose**
- Symbolic names for FPU registers under MIPS ABIs, including caller/callee-saved partitions and argument/return registers.

**Important symbols/configuration**
- Common return regs: `fv0`, `fv1`.
- ABI-dependent mappings:
  - O32/N32 callee-saved: `fs0..fs5`.
  - N32/N64 arg regs: `fa0..fa7`; caller-saved `ft0..ft7`.
  - O32 adds paired “high part” aliases (`fa0f`, `ft0f`, `fs0f`, etc.) for 32-bit register pairing conventions.
  - N64 adds `ft8..ft13`, `fs0..fs7`; N32 has distinct `ft8..ft15`.
- Control register alias: `fcr31`.

**Dependencies**
- `<sgidefs.h>` for `_MIPS_SIM` ABI selection.

**Integration role**
- Used by MIPS floating-point asm to improve readability and enforce ABI-correct register use.

**Risks**
- High risk of silent calling-convention breakage if wrong ABI branch is assumed.
- O32 paired-register conventions (`*f` aliases) are easy to misuse when mixing float/double operations.

**Study notes**
- Keep a per-ABI register map handy; N32 differs from both O32 and N64 in non-obvious ways.

---

### `sources/base-system/glibc/sysdeps/mips/sys/regdef.h`

**Purpose**
- Symbolic names for GPRs and ABI-dependent argument/temp register aliases.

**Important symbols/configuration**
- Core aliases: `zero`, `AT`, `v0/v1`, `a0..`, `t*`, `s*`, `gp`, `sp`, `fp/s8`, `ra`.
- ABI split:
  - Non-O32: `a4..a7` occupy `$8..$11`, `t0..t3` shift to `$12..$15`.
  - O32: `t0..t7` occupy `$8..$15`; `ta0..ta3` map to `t4..t7`.
- Special aliases: `jp` as `$25` (PIC jump register), `k0/k1` kernel scratch.

**Dependencies**
- `<sgidefs.h>` for `_MIPS_SIM`.

**Integration role**
- Foundation include for virtually all MIPS asm code to avoid hard-coded numeric registers and encode ABI calling convention differences.

**Risks**
- Cross-ABI confusion around `$8..$15` usage (args vs temps) is a common source of hard-to-debug corruption.
- `AT` usage interacts with assembler `.set at/noat`; macro code must respect assembler state.

**Study notes**
- This file is the canonical GPR naming layer; combine with `asm.h` prologue/stack macros for safe asm routines.

---

### `sources/base-system/glibc/sysdeps/mips/sys/tas.h`

**Purpose**
- Declares and optionally inlines `_test_and_set` atomic primitive using LL/SC loop for MIPS.

**Important symbols/configuration**
- API: `extern int _test_and_set(int *__p, int __v)`.
- Attributes: `__THROW`, `__nomips16__`; inline variant under `__USE_EXTERN_INLINES`.
- Inline asm sequence:
  - `sync` barrier before/after,
  - `ll` load-linked,
  - compare old value with requested `__v`,
  - `sc` store-conditional retry loop (`beqz %1,1b`).
- Special case for O32 old ISA / R5900: temporary `.set mips2` enabling LL/SC even when target reports MIPS III oddly.

**Dependencies**
- `<features.h>` for inline/namespace macros and exception spec wrappers.
- `<sgidefs.h>` and predefined `__mips` / `_MIPS_ARCH_R5900`.

**Integration role**
- Low-level lock primitive used by higher-level synchronization code in glibc on MIPS.

**Risks**
- Correctness depends on LL/SC availability and toolchain ISA mode handling.
- Memory ordering is only via explicit `sync`; any future edits must preserve barrier placement.
- `__nomips16__` is essential; compiling in MIPS16 mode would break instruction availability/encoding assumptions.

**Study notes**
- Good example of architecture-specific atomic fallback handling (R5900 quirk).
- Verify callers’ expected semantics: function returns previous value in memory (`__r`).

---

### `sources/base-system/glibc/sysdeps/mips/sys/ucontext.h`

**Purpose**
- Defines MIPS System V ABI user context types (`ucontext_t`, `mcontext_t`, register sets) used by signals/context switching APIs.

**Important symbols/configuration**
- `greg_t` width depends on ABI (`uint32_t` O32, `uint64_t` otherwise).
- `__NGREG` = 36 general slots; `gregset_t` array type.
- Optional register index enum (`CTX_R0` … `CTX_EPC`) under `__USE_MISC`.
- `fpregset_t` layout:
  - O32: union with 16 doubles / 32 floats / 32 uint regs.
  - Non-O32: 32 doubles or 64-bit raw regs.
  - plus `fp_csr`, `fp_pad`.
- `mcontext_t`: `gpregs` + `fpregs`.
- `ucontext_t`: flags, link, signal mask, stack, machine context, reserved padding.
- Naming indirection via `__ctx(...)` to expose/public-hide field names depending on feature set.

**Dependencies**
- `<features.h>`, `<bits/types.h>`, `<bits/types/sigset_t.h>`, `<bits/types/stack_t.h>`, `<sgidefs.h>`.

**Integration role**
- ABI contract between kernel signal frame/state and libc user APIs (`getcontext/setcontext/makecontext`, signal handlers).

**Risks**
- Layout/size is ABI-sensitive and externally consumed; incompatible edits break binary interfaces.
- `__USE_MISC` changes visible field names/macros; source compatibility can differ by feature-test macros.
- Reserved area (`__glibc_reserved1[48]`) should be treated as opaque future-proofing.

**Study notes**
- Treat this as an ABI data-structure definition, not just internal libc detail.
- When debugging signal/context issues, map `gregset_t` indices through `CTX_*` constants first.

