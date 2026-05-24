# Research: sources/base-system/glibc/resource/bits/types/struct_rusage.h

Source group: `group-002569-9d31c6709acd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/resource/bits/types/struct_rusage.h`

**Purpose**
Defines glibc’s internal canonical layout for `struct rusage`, the data structure returned by resource-usage interfaces (notably `getrusage`) to report CPU time, memory, paging, I/O, IPC, signal, and context-switch counters.

**Important symbols / configuration**
- Include guard: `__rusage_defined`.
- Type dependencies:
  - `struct timeval` fields: `ru_utime`, `ru_stime`.
  - Counter fields exposed as `long int` API members (`ru_maxrss`, `ru_minflt`, etc.).
- ABI/layout mechanism:
  - Each counter is an anonymous `union` of:
    - public API field (`long int ...`)
    - internal syscall-width mirror (`__syscall_slong_t __..._word`)
  - Comment explicitly states this preserves kernel-compatible layout while keeping API type `long int`.
  - Uses `__extension__` for GNU C anonymous union support without strict warnings.

**Dependencies**
- `#include <bits/types.h>` for internal scalar typedefs like `__syscall_slong_t`.
- `#include <bits/types/struct_timeval.h>` for `struct timeval`.
- Implicitly consumed by higher-level headers/APIs in glibc resource accounting path.

**Integration role**
- Serves as a low-level ABI contract between glibc user-facing type expectations and kernel/syscall data layout constraints.
- Central to compatibility across architectures/ABIs where syscall signed-long width may differ from C `long` (example in comment: x32).

**Risks / caveats**
- Endianness caveat is documented: this union approach is only correct on little-endian machines when `__syscall_slong_t != long int`.
- Any field reorder/type change would be ABI-breaking for programs expecting stable `struct rusage` memory layout.
- Some fields may legitimately remain zero on systems that do not track corresponding metrics; consumers must not assume all counters are meaningful.

**Study notes**
- Distinguish API type stability (`long int`) from syscall ABI width (`__syscall_slong_t`): this file is about that tension.
- Resource fields beyond CPU times are mostly historical Unix metrics; portability expectations should be conservative.
- For architecture-specific behavior, follow where this header is included in glibc’s `resource` implementation and syscall marshalling paths.

