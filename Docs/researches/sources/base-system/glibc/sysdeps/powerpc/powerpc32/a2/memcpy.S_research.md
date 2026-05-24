# Research: sources/base-system/glibc/sysdeps/powerpc/powerpc32/a2/memcpy.S

Source group: `group-002862-9564289f502f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/powerpc/powerpc32/a2/memcpy.S`

### Purpose
Highly tuned `memcpy` for PowerPC A2 (32-bit), optimized for aligned bulk copying with cache-aware prefetch and destination cache-line zeroing. It returns `dst` in `r3` and has fast paths for tiny, medium, and large sizes.

### Important Symbols / Configuration
- `PREFETCH_AHEAD=4`: max source cache lines prefetched ahead.
- `ZERO_AHEAD=2`: destination `dcbz` distance in cache lines.
- `EALIGN(memcpy, 5, 0)`, `CALL_MCOUNT`: entry/alignment/profiling glue.
- `__GLRO(... _dl_cache_line_size ...)`: runtime cache-line size lookup from rtld global RO state.
- `L(cachelineset)` / `L(cachelinenotset_loop)`: split between cache-aware and generic fallback.
- `L(big_lines)`: separate 128-byte cache-line path; default bulk path handles 64-byte lines.
- Tail handling via `L(lessthancacheline)`, `L(do_lt16)`, `L(shortcopy)`.

### Dependencies
- Headers/macros: `sysdep.h`, `rtld-global-offsets.h`, `SETUP_GOT_ACCESS`, `__GLRO`, `END`, `libc_hidden_builtin_def`.
- Architecture features: `.machine a2`, cache ops (`dcbt`, `dcbz`), FP load/store (`lfd/stfd`) for throughput.
- PIC-specific GOT/LR handling under `#ifdef PIC`.

### Integration Role
- ISA-specific backend for libc `memcpy` symbol on `powerpc32/a2`.
- Uses loader-provided cache-line size to choose optimal loop shape at runtime.
- Hidden builtin def integrates with internal libc calls and symbol resolution.

### Risks / Caveats
- `memcpy` semantics only: overlapping regions are undefined (no backward-copy protection).
- Heavy dependence on cache behavior assumptions (64/128-byte lines); nonstandard settings fall back to slower generic loop.
- Uses `dcbz` (cache-line zero) during copy; safe for normal RAM but unsuitable conceptually for MMIO-like destinations.
- Uses FP registers (`fp9`-`fp12`) in tight loops; correctness depends on ABI/kernel handling of FP context.
- Complex control-flow/CR-bit dispatch increases maintenance and verification cost.

### Study Notes
- Register strategy: `r3` return/dst base, `r4` src cursor, `r5` remaining len, `r6` dst cursor, `r7` src-dst delta/align helpers.
- Alignment-first design: fix dst to 16-byte boundary, then to cache-line boundary, then run unrolled cache-line loops.
- Two-stage bulk loops: prefetched phase (`r11` lines) then remaining full-line phase (`r10` lines), then 16-byte chunks and byte tail.
- Good target for benchmarking experiments: compare cache-line-set vs unset behavior and 64 vs 128-byte paths.

