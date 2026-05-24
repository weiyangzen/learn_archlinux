# Research: sources/base-system/glibc/sysdeps/powerpc/powerpc64/cell/memcpy.S

Source group: `group-002947-44d80003c87e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/cell/memcpy.S`

**Purpose**
- PowerPC64 CELL-optimized `memcpy` implementation for glibc (`ENTRY_TOCLESS (MEMCPY, 5)`), tuned for CELL BE cache/memory latency.
- Focuses on high-throughput copies via alignment handling, cacheline-sized unrolled loops, source prefetch, and destination cacheline zeroing.

**Important Symbols / Configuration**
- `MEMCPY` macro defaults to `memcpy` if not overridden.
- `PREFETCH_AHEAD 6`: number of source cache lines prefetched ahead.
- `ZERO_AHEAD 4`: number of destination cache lines ahead for `dcbz`.
- Key control-flow labels:
  - `.Lshortcopy`: <=15-byte path using CR-bit-driven 8/4/2/1 copy.
  - `.Ldst_unaligned` / `.Ldst_aligned`: align destination to 16-byte boundary.
  - `.Lcachelinealigned`, `.Louterloop`, `.Lloop`, `.Lloop2`: main bulk-copy engines.
  - `.Llessthancacheline`, `.Lcopy_remaining`, `.Ldo_lt16`: tail handling.
- Uses `dcbt` (prefetch) and `dcbz` (cache block zero) plus aggressive unrolling for 128-byte cache lines.

**Dependencies**
- Includes `sysdep.h` for glibc asm macros (`ENTRY_TOCLESS`, `END_GEN_TB`, `CALL_MCOUNT`, visibility defs).
- Relies on PowerPC64 ISA features (`ld/std/ldu/stdu`, CR field ops, cache-control instructions).
- Architecture-specific assumptions from comments: CELL cache hierarchy and 128-byte cacheline behavior.

**Integration Role**
- Architecture+microarchitecture-specific backend for libc `memcpy` in `sysdeps` tree.
- Exported as hidden builtin def (`libc_hidden_builtin_def (memcpy)`), enabling internal fast-path use by libc and compiler-builtins integration.

**Risks / Caveats**
- `memcpy` semantics only: no overlap safety (caller must use `memmove` for overlap).
- Performance is tightly tuned to CELL behavior; may underperform or behave suboptimally on non-CELL PPC64 variants.
- Correctness depends on precise alignment math and CR-bit dispatch; hard to maintain/debug.
- `dcbz` usage assumes safe cacheline-zero-then-fill strategy under this access pattern.

**Study Notes**
- Read in phases: prologue/small copy, dst alignment, cacheline alignment, prefetch scheduling, bulk loops, tail.
- Track register roles while reading:
  - `r3` dst (return base saved via `mr r6,r3`), `r4` src, `r5` len.
  - `r6` moving dst ptr, `r4` becomes moving src ptr, `r7/r8/...` temp/counters.
- The routine minimizes branch/latency penalties by:
  - CR-bit decomposed partial-word copy for alignment/tails.
  - 128-byte unrolled loop with prefetch + `dcbz` distance controls.
  - Secondary 32-byte stride loop (`.Lloop2`) for residual aligned chunks.

