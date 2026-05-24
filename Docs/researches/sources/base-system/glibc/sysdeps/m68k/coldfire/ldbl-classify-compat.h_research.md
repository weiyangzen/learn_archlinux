# Research: sources/base-system/glibc/sysdeps/m68k/coldfire/ldbl-classify-compat.h

Source group: `group-002773-ba52dd10c450`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/m68k/coldfire/ldbl-classify-compat.h`

**Purpose**
- Enables long-double classification compatibility entry points on m68k/Coldfire builds that may not have full `long double` support.

**Important symbols / configuration**
- Include guard: `COLDFIRE_LDBL_CLASSIFY_COMPAT_H`.
- Feature switch: `#define LDBL_CLASSIFY_COMPAT 1`.
- Comment documents intended compatibility functions: `__finitel`, `__isinfl`, `__isnanl`.

**Dependencies**
- No direct includes; consumed by other glibc build logic that checks `LDBL_CLASSIFY_COMPAT`.

**Integration role**
- Acts as a target-specific compatibility knob in `sysdeps/m68k/coldfire`.
- Helps preserve binary compatibility for code expecting long-double classify symbols even when ABI/runtime uses reduced or aliased long-double behavior.

**Risks / caveats**
- Compatibility symbols may exist without full semantic parity of true extended-precision `long double`.
- If downstream assumes full precision/type behavior rather than symbol presence, subtle runtime differences are possible.

**Study notes**
- Trace all `LDBL_CLASSIFY_COMPAT` uses in glibc to confirm where wrappers/aliases are emitted.
- Verify how ColdFire long-double ABI is configured in surrounding m68k sysdeps.

---

### FILE: `sources/base-system/glibc/sysdeps/m68k/coldfire/sysdep.h`

**Purpose**
- Defines ColdFire-specific assembler helper macros for PC-relative operations and GOT loading, layered on top of generic m68k sysdeps.

**Important symbols / configuration**
- Base include: `#include <sysdeps/m68k/sysdep.h>`.
- Assembler-path macros (`__ASSEMBLER__`):
  - `PCREL_OP(OP, SRC, DST, TMP)`: materializes `SRC - .` into temp and performs `OP` using PC-relative indexed addressing.
  - `LOAD_GOT(R)`: loads `_GLOBAL_OFFSET_TABLE_` address via `@GOTPC` then `lea` fixup.
- C-preprocessor string form for inline asm (non-assembler path):
  - `PCREL_OP(OP, SRC, DST, TMP, PC)` where `PC` is passed explicitly to support normal and extended asm spellings.

**Dependencies**
- Relies on m68k/Coldfire assembler syntax, register naming, and relocation forms (e.g., `@GOTPC`).
- Depends on toolchain/linker support for `_GLOBAL_OFFSET_TABLE_` and PC-relative relocations.

**Integration role**
- Shared low-level primitive header for ColdFire assembly and inline-assembly code across glibc sysdeps.
- Centralizes PIC/GOT and PC-relative access patterns to keep architecture code consistent and relocatable.

**Risks / caveats**
- Magic offsets (`-8`, `-6`) are architecture/encoding-sensitive; fragile if instruction sequence or assembler expectations change.
- Macro misuse (wrong temp register, wrong `PC` token in extended asm) can produce hard-to-debug relocation/runtime faults.
- Tight coupling to specific m68k ColdFire ABI/toolchain behavior.

**Study notes**
- Compare with `sysdeps/m68k/sysdep.h` to separate generic vs ColdFire overrides.
- Audit call sites to validate assumptions about clobbers/temp-register lifetime.
- Check whether any modern toolchain changes affect `@GOTPC` or these fixed displacement constants.

