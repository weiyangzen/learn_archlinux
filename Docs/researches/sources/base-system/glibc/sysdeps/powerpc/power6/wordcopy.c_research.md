# Research: sources/base-system/glibc/sysdeps/powerpc/power6/wordcopy.c

Source group: `group-002855-ebceef5334ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/powerpc/power6/wordcopy.c`

### Purpose
Implements low-level word-at-a-time copy helpers used by glibc memory-copy routines on PowerPC/POWER6 paths, covering forward/backward copy and aligned/misaligned source cases for overlap-safe block movement.

### Important symbols and configuration
- `op_t`, `OPSIZ`, `MERGE`, `__WORDSIZE`: imported via `<memcopy.h>`; define machine word type/size and bit-merge behavior.
- Macro-overridable function names:
  - `WORDCOPY_FWD_ALIGNED` (default `_wordcopy_fwd_aligned`)
  - `WORDCOPY_FWD_DEST_ALIGNED` (default `_wordcopy_fwd_dest_aligned`)
  - `WORDCOPY_BWD_ALIGNED` (default `_wordcopy_bwd_aligned`)
  - `WORDCOPY_BWD_DEST_ALIGNED` (default `_wordcopy_bwd_dest_aligned`)
- Internal loop macros:
  - `fwd_align_merge(align)` and `bwd_align_merge(align)` perform two-word unrolled merged copies for misaligned source.
- `len` is in `op_t` words, not bytes.

### Dependencies
- Standard: `<stddef.h>` for `size_t`.
- Glibc internals: `<memcopy.h>` for architecture-tuned types/macros and shift/merge semantics.
- Assumes caller-established preconditions about direction and alignment.

### Integration role
- Serves as a backend primitive likely selected by higher-level `memcpy`/`memmove` logic after deciding:
  - copy direction (forward vs backward for overlap handling),
  - destination alignment,
  - whether source is aligned.
- Uses manual unrolling (`2 * OPSIZ`) for throughput and predictable control flow.

### Risks and fragility
- Extremely sensitive pointer arithmetic on `long int` addresses; incorrect assumptions can break on ABI changes.
- Misalignment handling relies on exact `MERGE` and shift math (`sh_1`, `sh_2`); off-by-one/bit errors corrupt data silently.
- `srcp &= -OPSIZ` depends on two’s-complement/alignment mask behavior.
- `len` units are easy to misuse from callers expecting bytes.
- Performance/behavior can regress if loop structure or odd-length prologue/epilogue is altered.

### Study notes
- Read this with corresponding generic `memcopy`/`memmove` dispatch code to see call-site invariants.
- Verify how `MERGE` is defined on PowerPC in `memcopy.h` to confirm endian and shift direction assumptions.
- For auditing, test matrix should include:
  - odd/even `len`,
  - all source misalignment offsets `1..OPSIZ-1`,
  - forward/backward overlap boundaries,
  - minimal sizes (`len==1`, `len==2`).

