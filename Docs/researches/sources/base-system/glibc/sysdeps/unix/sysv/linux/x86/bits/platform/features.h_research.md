# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/x86/bits/platform/features.h

Source group: `group-003204-535fc5fca473`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/x86/bits/platform/features.h`

### Purpose
Provides a small x86-specific inline helper to read CET (Control-flow Enforcement Technology) enablement state from thread-local runtime data (TCB), exposing whether IBT or SHSTK is active for the current thread.

### Important Symbols / Configuration
- Include guard contract:
  - Errors out unless included via `<sys/platform/x86.h>` (`_SYS_PLATFORM_X86_H` must be set).
- CET bit definitions in TCB `feature_1` field:
  - `x86_feature_1_ibt = 1U << 0`
  - `x86_feature_1_shstk = 1U << 1`
- Inline API:
  - `x86_cpu_cet_active(unsigned int __index)`
  - Checks `__index == x86_cpu_IBT` to choose IBT bit; otherwise checks SHSTK bit.
- Arch/model conditionals:
  - Only implemented on `__x86_64__`; otherwise always returns `false`.
  - Uses different FS-relative offsets based on `__LP64__`:
    - LP64: `fs:72`
    - non-LP64 x86_64 ABI variant: `fs:40`

### Dependencies
- Depends on definitions from `<sys/platform/x86.h>` (notably `x86_cpu_IBT`).
- Depends on glibc’s internal TCB layout and Linux x86 TLS access via `%fs`.
- Uses inline assembly and assumes compiler/ABI support for the specified segment-offset loads.

### Integration Role
Acts as a low-level fast path for runtime CET feature queries, likely used by higher-level platform/feature APIs in glibc without requiring CPUID re-checks, by reading per-thread cached state.

### Risks / Caveats
- Hard-coded TCB offsets are ABI-sensitive; mismatch with TCB layout changes would break correctness.
- Non-`x86_64` always returns `false`, so callers must not assume CET detection is portable across x86 variants here.
- Function treats any non-`x86_cpu_IBT` index as SHSTK query; invalid indices are not explicitly rejected.

### Study Notes
- Track where `x86_cpu_IBT` and related index constants are defined and validated.
- Verify TCB `feature_1` field definition and offset provenance in glibc TLS/TCB headers for the target ABI.
- Check call sites for assumptions about invalid index handling and non-x86_64 behavior.

