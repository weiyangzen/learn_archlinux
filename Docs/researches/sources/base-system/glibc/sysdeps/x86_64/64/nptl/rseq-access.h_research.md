# Research: sources/base-system/glibc/sysdeps/x86_64/64/nptl/rseq-access.h

Source group: `group-003232-04f17d068d7c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/64/nptl/rseq-access.h`

### Purpose
Architecture-specific (`x86_64`) macro layer for direct access to fields in the thread’s restartable-sequences (RSEQ) area. It standardizes read/write access patterns and enforces allowed field sizes at compile time.

### Important symbols / configuration
- `RSEQ_GETMEM(member)`: Direct read from `struct rseq_area` via FS-segment-relative pointer.
- `RSEQ_GETMEM_ONCE(member)`: Direct read using `volatile` access for single-copy atomicity semantics (prevents compiler from coalescing/eliding access).
- `RSEQ_SETMEM(member, value)`: Direct write.
- `RSEQ_SETMEM_ONCE(member, value)`: `volatile` write variant with single-copy atomicity semantics.
- `_Static_assert(...)`: Ensures member size is exactly `1`, `4`, or `8` bytes.
- `__seg_fs`: x86_64 TLS/segment annotation; access is through FS base.
- `__rseq_offset`: Offset/pointer base to current thread’s RSEQ area.
- Uses GNU C statement expressions `({ ... })`, so this is compiler-extension-dependent code.

### Dependencies
- Requires `struct rseq_area` definition (external to this header).
- Requires `__rseq_offset` and `__seg_fs` support from surrounding glibc/x86 TLS infrastructure.
- Assumes compiler/toolchain supports C11 `_Static_assert` and GNU extensions used here.

### Integration role
- Serves as a low-level primitive used by NPTL/rseq code paths that need fast per-thread state access without function-call overhead.
- Provides a common contract for “normal” vs “ONCE” accesses, helping higher-level rseq logic express intent around access visibility/atomicity at compiler level.

### Risks / caveats
- `volatile` gives compiler-level single-access behavior, not full memory-order synchronization; misuse could lead to concurrency bugs if stronger ordering is assumed.
- Strict size check (1/4/8) rejects other field sizes; changes to `struct rseq_area` layout can break builds.
- FS-segment assumptions are arch/ABI-specific; portability is intentionally limited.
- Macros evaluate `value` once in assignment context, but macro usage still carries typical expression-side-effect risks if misused.

### Study notes
- Compare with other architectures’ `rseq-access.h` to see how TLS segment/addressing differs.
- Trace where `__rseq_offset` is initialized and how `struct rseq_area` maps to kernel rseq registration.
- Distinguish “single-copy atomicity semantics” here from C11 atomics/fences used elsewhere in glibc.

