# Research: sources/multimedia/sof/src/platform/amd/rembrandt/include/arch/xtensa/tie/xt_datacache.h

Source group: `group-025947-0b0c846b5174`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/platform/amd/rembrandt/include/arch/xtensa/tie/xt_datacache.h`

**Purpose**
- Auto-generated Xtensa TIE header exposing data-cache and prefetch instruction intrinsics to C/C++ for Cadence XCC builds.
- Provides function prototypes plus `XT_*` macro aliases for easier call sites.

**Important Symbols / Configuration**
- Include guards and target/compiler gating:
  - `_XTENSA_xt_datacache_HEADER`
  - `__XTENSA__`, `__XCC__`
  - excluded for `_ASMLANGUAGE`, `_NOCLANGUAGE`, `__ASSEMBLER__`
- Core dependency include: `#include <xtensa/tie/xt_core.h>` (defines `immediate`, core types/toolchain glue).
- Intrinsic families (all declared `extern`):
  - Cache hit/update/writeback/invalidate style ops: `DHI`, `DHU`, `DHWB`, `DHWBI`, `DII`, `DIU`, `DIWB`, `DIWBI`, `DIWBUI_P`
  - Prefetch ops and variants: `DPFL`, `DPFM_B`, `DPFR`, `DPFW`, `DPFRO`, `DPFWO`, `*_B`, `*_BF`
  - Cache tag/word load-store controls: `LDCT`, `LDCW`, `SDCT`, `SDCW`
  - Prefetch flow control/synchronization: `PFEND_A`, `PFEND_O`, `PFNXT_F`, `PFWAIT_A`, `PFWAIT_R`
- Public call surface normalized via macros, e.g. `#define XT_DHI _TIE_xt_datacache_DHI`.

**Dependencies**
- Hard-coupled to Xtensa/XCC toolchain semantics for TIE intrinsics.
- Uses non-standard operand type `immediate` and compiler-enforced in/out constraints not expressible in C syntax.

**Integration Role**
- Platform low-level ABI boundary for cache/prefetch control used by architecture-specific code in SOF AMD Rembrandt Xtensa path.
- Lets higher-level platform code invoke generated hardware instructions through stable macro names (`XT_*`), insulating call sites from raw `_TIE_*` names.

**Risks**
- Non-portable: unavailable outside Xtensa+XCC; silent build exclusion under other compilers/targets can hide missing behavior.
- Misuse risk around immediate-vs-register variants (`... immediate i` vs `... int i`) and special inout semantics (`DIWBUI_P` comment-only contract).
- Auto-generated file: manual edits are fragile and likely overwritten.
- No MISRA checking (explicit Parasoft suppression), so safety/compliance review must happen elsewhere.

**Study Notes**
- Treat as generated ISA binding, not business logic.
- When tracing behavior, map `XT_*` macros back to `_TIE_xt_datacache_*` prototype signatures first, then confirm instruction semantics in Xtensa/TIE ISA docs or generation sources.
- Verify call sites choose correct `_B`/`_BF`/immediate forms and required ordering/wait primitives (`PFWAIT_*`, `PFEND_*`) for correctness.

