# Research: sources/base-system/glibc/sysdeps/powerpc/powerpc64/a2/memcpy.S

Source group: `group-002898-9b99266cfc35`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/powerpc/powerpc64/a2/memcpy.S`

**Purpose**
- PowerPC64 A2-specific `memcpy` implementation for glibc, optimized for throughput across size/alignment cases.
- Handles small copies directly, and large copies with cache-line-aware loops, prefetch (`dcbt`), and destination cache-line zeroing (`dcbz`).

**Important symbols / configuration**
- `ENTRY (MEMCPY, 5)` / `END_GEN_TB (MEMCPY,TB_TOCLESS)`: function entry/exit macro wiring for ABI/toolchain.
- `MEMCPY` macro defaults to `memcpy` unless overridden.
- `PREFETCH_AHEAD=4`, `ZERO_AHEAD=2`: tune prefetch/zero distance policy.
- `__GLRO_DEF(dl_cache_line_size)` + `__GLRO(...)`: runtime-read cache line size from dynamic loader global RO state.
- Key paths/labels:
  - `L(shortcopy)`: <=15-byte tail/small copy.
  - `L(cachelinenotset_*)`: fallback when cache-line size is unavailable (`r9==0`).
  - `L(cachelineset)`: main optimized path.
  - `L(big_lines)`: dedicated 128-byte cache-line variant.
  - `L(lessthancacheline)`: tail handling after bulk loops.

**Dependencies**
- Includes `sysdep.h` and `rtld-global-offsets.h` for ABI/macro/runtime-offset plumbing.
- Depends on PowerPC A2 ISA features (`.machine a2`) and cache-control instructions (`dcbt`, `dcbz`).
- Uses glibc symbol visibility helpers (`libc_hidden_builtin_def`).

**Integration role**
- Architecture-tuned backend for glibc’s `memcpy` symbol on `powerpc64/a2`.
- Runtime cache-line-size branch lets one binary adapt to differing cache-line setups (notably 64 vs 128), while preserving a generic fallback path.

**Risks / caveats**
- `memcpy` semantics assume non-overlapping ranges; overlap would be undefined behavior (expected at API level).
- Heavy micro-architecture tuning: performance sensitivity to real A2/cache behavior; prefetch/zero heuristics may not generalize.
- Complex control-flow/state in registers/CR fields increases maintenance risk for subtle bugs in edge-length/alignment transitions.
- Cache-line-size-not-set fallback is correctness-oriented but significantly less optimized.

**Study notes**
- Good reading order: `shortcopy` -> alignment prologue -> `cachelineset` (64-byte path) -> `big_lines` (128-byte path) -> shared tail.
- Watch register roles (`r3` return, `r4` src, `r5` len, `r6` dst) and when pointers are bias-adjusted for `ldu/stdu`.
- Compare duplicated 64B/128B loop bodies to understand how cache-line geometry drives unroll shape and prefetch distance.

