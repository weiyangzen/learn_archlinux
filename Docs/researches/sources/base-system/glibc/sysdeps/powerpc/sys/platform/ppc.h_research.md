# Research: sources/base-system/glibc/sysdeps/powerpc/sys/platform/ppc.h

Source group: `group-002978-b60817b4f8a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/sys/platform/ppc.h`

**Purpose**
- PowerPC-specific user-space helper header in glibc.
- Exposes inline primitives for:
  - Reading the Time Base register (`__ppc_get_timebase`)
  - Shared-resource hint instructions (`__ppc_yield`, `__ppc_mdoio`, `__ppc_mdoom`)
  - Program Priority Register (PPR) priority hints (`__ppc_set_ppr_*`)

**Important symbols / configuration**
- Include guard: `_SYS_PLATFORM_PPC_H`.
- `__ppc_get_timebase(void) -> uint64_t`
  - Uses `__builtin_ppc_get_timebase()` when `__GNUC_PREREQ(4,8)`.
  - Fallback asm:
    - `__powerpc64__`: single `mfspr` (SPR 268).
    - 32-bit PPC: `mftbu/mftbl/mftbu` retry loop to avoid rollover inconsistency.
- Resource-hint no-op encodings via `or Rx,Rx,Rx`:
  - `__ppc_yield` (`or 27,27,27`)
  - `__ppc_mdoio` (`or 29,29,29`)
  - `__ppc_mdoom` (`or 30,30,30`)
- PPR setters (ISA 2.05+ pattern):
  - `med`: `or 2,2,2`
  - `med_low`: `or 6,6,6`
  - `low`: `or 1,1,1`
- `_ARCH_PWR8` gated (ISA 2.07 extension):
  - `very_low`: `or 31,31,31`
  - `med_high`: `or 5,5,5` (not always allowed; hardware may force medium)

**Dependencies**
- `<features.h>`: compiler feature test macros (`__GNUC_PREREQ`).
- `<stdint.h>`: fixed-width integer types.
- `<bits/ppc.h>`: PPC arch-specific definitions/macros (indirect config surface).

**Integration role**
- Low-level ABI-facing utility header for PPC builds under glibc `sysdeps`.
- Provides stable inline entry points so higher layers can use PPC timing and scheduling hints without embedding raw asm everywhere.

**Risks / caveats**
- Architecture-specific and non-portable by design.
- Hint/priority instructions are performance hints, not strict scheduling guarantees.
- `volatile asm` prevents motion of instruction itself, but these are not explicit memory barriers.
- `med_high` priority may be privilege/time-window constrained; behavior can degrade to medium.
- Correctness of 32-bit timebase read depends on the retry loop pattern (implemented here).

**Study notes**
- This header encodes ISA semantics through “harmless on older CPUs” `or Rx,Rx,Rx` forms.
- The 32-bit timebase triple-read loop is the key correctness pattern worth remembering for split high/low counter reads.
- `_ARCH_PWR8` marks where ISA 2.07-only PPR levels begin.

