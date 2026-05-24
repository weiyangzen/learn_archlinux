# Research: sources/base-system/glibc/sysdeps/mach/include/mach/mig_support.h

Source group: `group-002809-c7ef702a0f3c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/mach/include/mach/mach_traps.h`

### Purpose
Mach-specific glibc wrapper header that extends upstream `<mach/mach_traps.h>` with internal (`__*`) trap/function declarations used by libc/hurd internals while keeping them hidden from public ABI exposure.

### Important symbols / configuration
- `#include_next <mach/mach_traps.h>`: layers glibc additions on top of the base Mach header.
- Guarding:
  - `_MACH_MACH_TRAPS_H` include guard.
  - `_ISOMAC` gate excludes internal declarations for strict/public build contexts.
- Internal trap/function declarations:
  - `__mach_reply_port`, `__mach_thread_self`, `__mach_task_self`, `__mach_host_self`
  - `__swtch`, `__swtch_pri`
  - `__thread_switch`, `__evc_wait`
- `libc_hidden_proto(...)` on each symbol indicates hidden/internal symbol handling in glibc (avoid exporting as public interface).

### Dependencies
- Relies on Mach types/macros from the included base header (`mach_port_t`, `boolean_t`, `kern_return_t`, `mach_msg_timeout_t`).
- Relies on glibc internal visibility macro `libc_hidden_proto`.

### Integration role
Acts as an ABI/control boundary: Mach trap entry points are available to libc internals with hidden visibility, supporting Hurd/Mach runtime operations (thread/task/host ports, scheduling/thread switching, event wait) without widening public symbol surface.

### Risks
- Hidden-proto mismatches vs actual definitions can cause link/visibility issues.
- Signature drift from upstream Mach declarations can introduce subtle ABI/runtime bugs.
- `_ISOMAC` gating errors could leak internals or break internal-only consumers.

### Study notes
- Trace where each `__mach_*`/`__swtch*` symbol is defined and how hidden visibility is materialized in final ELF.
- Compare against upstream Mach headers to verify type/signature parity.
- Check call paths for `__thread_switch`/`__evc_wait` in Hurd threading/scheduler-related code.

---

## `sources/base-system/glibc/sysdeps/mach/include/mach/mig_support.h`

### Purpose
Mach MIG support wrapper header that adds glibc-internal symbol visibility and build-time safety shims around MIG runtime helpers, especially for multiarch/ifunc-sensitive configurations.

### Important symbols / configuration
- `#include_next <mach/mig_support.h>`: composes on top of base MIG support definitions.
- `_ISOMAC` gate keeps internal pieces out of strict/public contexts.
- Internal hidden prototypes:
  - `__mig_get_reply_port`
  - `__mig_dealloc_reply_port`
  - `__mig_init`
- `_LIBC` block includes `<libc-symbols.h>` and enables conditional macro overrides:
  - If `USE_MULTIARCH && (IS_IN(libmachuser) || IS_IN(libhurduser))`:
    - `memcpy(...) -> __mig_memcpy(...)`
    - `strlen(...) -> __mig_strlen(...)`
  - Comment states this avoids relocation loops from directly calling ifunc-enabled `memcpy`/`strlen`.

### Dependencies
- Base Mach MIG header content via `include_next`.
- glibc internal build macros (`_LIBC`, `USE_MULTIARCH`, `IS_IN(...)`).
- Internal helper implementations for `__mig_memcpy` and `__mig_strlen`.

### Integration role
Provides stable MIG helper interfaces for libc/hurd internals and prevents loader/relocation recursion hazards in libmachuser/libhurduser when multiarch ifunc resolution is active.

### Risks
- Macro remapping of `memcpy`/`strlen` can surprise maintainers and affect debugging if scope leaks.
- Missing or inconsistent `__mig_memcpy`/`__mig_strlen` implementations would break affected builds.
- Build-flag matrix complexity (`USE_MULTIARCH`, `IS_IN`) can hide config-specific failures.

### Study notes
- Verify where `__mig_memcpy`/`__mig_strlen` are defined and that they are safe in early relocation contexts.
- Audit compile units under `libmachuser`/`libhurduser` to confirm remap scope and necessity.
- Validate that hidden MIG prototypes align with final symbol visibility and call sites.

