# Research: sources/base-system/glibc/sysdeps/powerpc/powerpc32/cell/memcpy.S

Source group: `group-002864-3cb6fc394843`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/powerpc/powerpc32/cell/memcpy.S`

**Purpose**
- Architecture-tuned `memcpy` for CELL BE PowerPC (32-bit path), optimized for high memory latency by combining alignment handling, unrolled cache-line copying, source prefetch, and destination cache-line zeroing.
- Fast paths for large aligned transfers; fallback byte/word/dword copies for short tails.

**Important Symbols / Configuration**
- `PREFETCH_AHEAD 6`: number of source cache lines prefetched ahead.
- `ZERO_AHEAD 4`: distance for `dcbz` zeroing on destination.
- `EALIGN(memcpy, 5, 0)`, `END(memcpy)`, `libc_hidden_builtin_def(memcpy)`: glibc symbol/visibility and entry/exit macros.
- Key control-flow blocks:
  - `.Lshortcopy`: <=15-byte scalar/FPR mixed tail copy.
  - `.Ldst_unaligned` / `.Ldst_aligned`: destination alignment to 16B.
  - `.Louterloop` / `.Lloop`: main 128-byte cache-line unrolled body.
  - `.Lloop2`, `.Lcopy_remaining`, `.Ldo_lt16`: remainder handling.

**Dependencies / Assumptions**
- Depends on `sysdep.h` for ABI/macros/instrumentation (`CALL_MCOUNT`).
- Uses PowerPC-specific instructions: `dcbt`, `dcbz`, `lfd/lfdu`, `stfd/stfdu`, CR-bit branching.
- Assumes CELL cache characteristics (notably 128-byte lines) and benefits from avoiding dotted (`.`) instruction forms per comment.
- Uses volatile FP registers (`fp9`–`fp12`) as copy bandwidth helpers.

**Integration Role**
- Sysdeps override selected by glibc build/runtime for this architecture variant, replacing generic `memcpy` with hardware-specific implementation while exporting standard libc `memcpy`.

**Risks**
- Highly microarchitecture-specific tuning may underperform or behave poorly on non-CELL-compatible environments.
- `dcbz` behavior can be problematic for special memory mappings (device/cache-inhibited regions).
- Complexity/CR-bit branching increases maintenance and verification difficulty.
- As with standard `memcpy`, overlapping regions are not handled (caller must use `memmove`).

**Study Notes**
- Register strategy: `r3` return/dst, `r4` src, `r5` len, `r6` running dst, `r7` offset/alignment scratch.
- Core optimization pattern: align dst -> prefetch src -> copy full cache lines with FPR unroll -> 16-byte chunks -> 0..15-byte tail.

