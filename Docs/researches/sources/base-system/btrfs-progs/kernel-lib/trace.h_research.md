# Research: sources/base-system/btrfs-progs/kernel-lib/trace.h

## Purpose
Provides no-op trace hook stubs to satisfy tracing call sites in userspace builds where kernel trace infrastructure is absent.

## Important symbols/config
- Stubbed inline trace functions for workqueue lifecycle, extent state alloc/free, extent bit operations, and COW block events.
- Header guard: `__PROGS_TRACE_H__`.

## Dependencies
- `kerncompat.h` for types like `gfp_t`, `u64`, `u32`.
- Forward/incomplete struct references for btrfs internal types.

## Integration role
Allows source compatibility with kernel-origin code paths that emit tracepoints, without runtime tracing overhead.

## Risks
- Silent no-op behavior means instrumentation expectations are not met in userspace.
- If developers assume these hooks record diagnostics, debugging visibility can be reduced.

## Study notes
This is intentionally a shim; enabling real tracing would require alternative userspace instrumentation backend.
