# Research: sources/base-system/glibc/sysdeps/powerpc/power4/wordcopy.c

Source group: `group-002854-ad8ddfdb9612`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/powerpc/power4/wordcopy.c`

### Purpose
Implements low-level word-at-a-time copy helpers used by glibc memory-copy routines on PowerPC/power4 sysdeps. It provides forward/backward variants for aligned and source-misaligned cases, operating on `op_t` words (not bytes).

### Important Symbols / Configuration
- `WORDCOPY_FWD_ALIGNED` / `_wordcopy_fwd_aligned`
- `WORDCOPY_FWD_DEST_ALIGNED` / `_wordcopy_fwd_dest_aligned`
- `WORDCOPY_BWD_ALIGNED` / `_wordcopy_bwd_aligned`
- `WORDCOPY_BWD_DEST_ALIGNED` / `_wordcopy_bwd_dest_aligned`
- Compile-time macro indirection (`#ifndef ... #define ...`) allows symbol renaming/override.
- Uses `op_t`, `OPSIZ`, and `MERGE` from `memcopy.h`.
- Parameters are `long int dstp/srcp` + `size_t len`; `len` counts words.

### Dependencies
- `<stddef.h>` for `size_t`.
- `<memcopy.h>` for:
  - machine word type `op_t`
  - word size constant `OPSIZ`
  - bit-combine macro `MERGE(...)` for unaligned source reconstruction.

### Integration Role
These are internal building blocks for higher-level `memcpy`/`memmove` style paths after prologue/epilogue handling selects direction and alignment case:
- Forward vs backward handles overlap-safe direction logic.
- “dest aligned” variants support unaligned source by merging adjacent aligned loads into aligned destination stores.
- Loop unrolling by 2 words improves throughput while retaining odd-length handling.

### Risks / Fragility
- Pointer arithmetic via `long int` casts is architecture-sensitive; correctness assumes glibc’s ABI expectations.
- `srcp &= -OPSIZ` alignment trick depends on two’s-complement behavior and power-of-two `OPSIZ`.
- `MERGE` shift math (`sh_1`, `sh_2`) is delicate; off-by-one/width mistakes would silently corrupt data.
- Very low-level code with strict preconditions (alignment, word-count semantics); misuse upstream can cause faults or corruption.
- No explicit overlap checks here; correctness relies on caller picking forward/backward routine correctly.

### Study Notes
- Odd `len` is peeled first, then main loop processes 2 words each iteration.
- Unaligned-source paths preload boundary words (`a0/a1/a2`) and stitch output with `MERGE`.
- Backward variants treat `srcp/dstp` as end pointers (“finishing right before ...”), decrementing before stores.
- The “BE VERY CAREFUL” warning is justified: tiny changes can break alignment, aliasing, or overlap behavior across optimized libc paths.

