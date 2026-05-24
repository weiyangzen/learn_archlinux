# Research: sources/base-system/glibc/sysdeps/x86_64/htl/tcb-offsets.sym

Source group: `group-003254-701f7ac5c882`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/x86_64/htl/Implies`

- **Purpose**: Declares sysdeps inheritance for this directory: `x86/htl`.
- **Important symbols/config**: Single line `x86/htl` means this `x86_64/htl` layer reuses generic `x86/htl` machinery.
- **Dependencies**: glibc sysdeps resolver; parent `x86/htl` directory content.
- **Integration role**: Controls build-time selection/override order, so x86_64 HTL gets x86 HTL defaults unless overridden locally.
- **Risks**: Wrong or missing imply target can silently change selected implementations (ABI/runtime behavior shifts via sysdeps precedence).
- **Study notes**: Verify effective sysdeps resolution order for HTL builds to see which files are inherited vs overridden at `x86_64/htl`.

---

### `sources/base-system/glibc/sysdeps/x86_64/htl/Makefile`

- **Purpose**: Adds architecture/threading-specific build generation for constants headers in `csu`.
- **Important symbols/config**:
  - Conditional: `ifeq ($(subdir),csu)`
  - Action: `gen-as-const-headers += tcb-offsets.sym`
- **Dependencies**: glibc make framework (`subdir`, `gen-as-const-headers` convention), `tcb-offsets.sym`.
- **Integration role**: Ensures TCB field offsets are emitted as assembler-visible constants during startup/runtime support (`csu`) build stage.
- **Risks**: If this hook is skipped, asm/C boundary for TLS/TCB fields may desynchronize and break threading/signal/pointer-guard access.
- **Study notes**: Track where generated header from `tcb-offsets.sym` is consumed in x86_64 HTL asm sources.

---

### `sources/base-system/glibc/sysdeps/x86_64/htl/machine-sp.h`

- **Purpose**: Provides x86_64-specific primitive to read current stack pointer.
- **Important symbols/config**:
  - Macro: `__thread_stack_pointer()`
  - Uses GCC statement expression and register variable bound to `rsp`:
    `register uintptr_t __sp__ asm("rsp");`
- **Dependencies**: Compiler support for GNU extensions (statement expressions, `asm("rsp")` register binding); `uintptr_t` type availability from includer context.
- **Integration role**: Low-level helper for thread/runtime code needing current SP (e.g., stack bounds checks, signal/thread internals).
- **Risks**:
  - Non-portable GNU C extension usage.
  - Fragile if compiler semantics for fixed-register vars change.
  - Macro context assumes `uintptr_t` is already visible.
- **Study notes**: Compare with non-HTL or other-arch `machine-sp.h` variants to understand contract and include expectations.

---

### `sources/base-system/glibc/sysdeps/x86_64/htl/tcb-offsets.sym`

- **Purpose**: Defines named offsets into `tcbhead_t` for generated asm constants.
- **Important symbols/config**:
  - Includes: `<sysdep.h>`, `<tls.h>`, `<kernel-features.h>`
  - Offset entries:
    - `MULTIPLE_THREADS_OFFSET offsetof (tcbhead_t, multiple_threads)`
    - `SYSINFO_OFFSET offsetof (tcbhead_t, sysinfo)`
    - `POINTER_GUARD offsetof (tcbhead_t, pointer_guard)`
    - `SIGSTATE_OFFSET offsetof (tcbhead_t, _hurd_sigstate)`
- **Dependencies**: Exact `tcbhead_t` layout in TLS headers; glibc `gen-as-const` tooling; Hurd-specific field `_hurd_sigstate`.
- **Integration role**: Bridges C struct layout to assembly code so runtime/thread/signal paths can access TCB fields with ABI-correct offsets.
- **Risks**:
  - Any `tcbhead_t` layout change requires regen/rebuild; stale constants cause hard-to-debug runtime corruption.
  - Hurd-specific field use indicates platform coupling; portability is intentionally limited.
- **Study notes**: Map each constant to its asm consumers; validate that all accesses are through generated constants rather than hardcoded numbers.

