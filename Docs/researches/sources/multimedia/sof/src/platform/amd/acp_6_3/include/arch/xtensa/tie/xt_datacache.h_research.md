# Research: sources/multimedia/sof/src/platform/amd/acp_6_3/include/arch/xtensa/tie/xt_datacache.h

Source group: `group-025927-72594185d6e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/platform/amd/acp_6_3/include/arch/xtensa/tie/xt_datacache.h`

**Purpose**
- Auto-generated Xtensa TIE header exposing `xt_datacache` instruction intrinsics to C/C++ code.
- Acts as the compiler-facing API for low-level data-cache control, invalidation/writeback, prefetch, and cache test/read-write helper ops.

**Important symbols / configuration**
- Include guard: `_XTENSA_xt_datacache_HEADER`.
- Availability gates:
  - `__XTENSA__` (target architecture),
  - `__XCC__` (Xtensa compiler),
  - excluded for `_ASMLANGUAGE`, `_NOCLANGUAGE`, `__ASSEMBLER__`.
- Dependency include: `<xtensa/tie/xt_core.h>` (provides core Xtensa types/macros like `immediate`).
- Intrinsic prototypes: `_TIE_xt_datacache_*` (e.g., `DHI`, `DHWB`, `DIWB`, `DPF*`, `PFWAIT_*`, `LDCT/LDCW`, `SDCT/SDCW`).
- Public convenience macros: `XT_*` aliases mapped 1:1 to `_TIE_*` functions.

**Dependencies**
- Hard dependency on Xtensa toolchain/compiler semantics for TIE intrinsics.
- Relies on compiler-enforced operand constraints (not expressible fully in C signatures; called out in comments).

**Integration role**
- Platform-layer hardware interface for ACP 6.3 Xtensa builds in SOF.
- Used by architecture-specific runtime/driver code to emit cache-related instructions without inline assembly.

**Risks / caveats**
- Not portable beyond Xtensa + XCC; symbols disappear outside guarded build conditions.
- Auto-generated: manual edits are unsafe and will be overwritten.
- Misuse risk with immediate vs non-immediate forms (`..._B` variants vs `immediate` variants).
- `/*inout*/` semantics (e.g., `DIWBUI_P`) depend on compiler understanding, not C type system.
- Explicitly marked as not MISRA checked.

**Study notes**
- Read this as an ABI surface, not implementation.
- Naming pattern is key: families (`DH*`, `DI*`, `DPF*`, `PF*`, `LDC*/SDC*`) indicate operation classes.
- When tracing behavior, next step is call-site analysis in platform cache-management code plus Xtensa ISA/TIE docs for exact instruction semantics.

