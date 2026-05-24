# Research: sources/base-system/glibc/mach/mach/mig_support.h

Source group: `group-002407-2166da32dea2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/mach/mach/error.h`
- **Purpose**: Defines Mach error code encoding/decoding scheme and canonical system IDs for `mach_error_t` values.
- **Important symbols/config**:
  - Type alias: `typedef kern_return_t mach_error_t;`
  - Bit layout macros: `err_system(x)`, `err_sub(x)`, `err_get_system(err)`, `err_get_sub(err)`, `err_get_code(err)`
  - Masks: `system_emask`, `sub_emask`, `code_emask`
  - System namespaces: `err_kern`, `err_us`, `err_server`, `err_mach_ipc`, `err_bootstrap`, `err_hurd`, `err_local`, etc.
  - Convenience: `unix_err(errno)` maps Unix errno into Mach error space.
- **Dependencies**: `<mach/kern_return.h>` for `kern_return_t`.
- **Integration role**: Shared ABI contract for any Mach/Hurd code that constructs or interprets error returns across kernel, servers, IPC, and user libraries.
- **Risks**:
  - Bitfield misuse (wrong shift/mask) can silently misclassify errors.
  - `unix_err(errno)` assumes subsystem `3`; consumers must agree on this convention.
  - Macro-based encoding has no type safety.
- **Study notes**:
  - Error value is a packed 32-bit integer: 6-bit system, 12-bit subsystem, 14-bit code.
  - `ERR_SUCCESS`/`err_none` are both zero; useful when grepping mixed codebases.

---

### `sources/base-system/glibc/mach/mach/mach.h`
- **Purpose**: Backward-compatibility shim so includes of `<mach/mach.h>` still resolve.
- **Important symbols/config**: Only `#include <mach.h>`.
- **Dependencies**: Delegates entirely to top-level `<mach.h>`.
- **Integration role**: Prevents breakage in older sources expecting nested header path.
- **Risks**:
  - Minimal direct risk; behavior depends fully on the target `<mach.h>`.
  - Potential include-order surprises if projects rely on legacy path semantics.
- **Study notes**:
  - This is an indirection header, not a functional API definition point.

---

### `sources/base-system/glibc/mach/mach/mach_traps.h`
- **Purpose**: Declares core Mach trap/system-call interfaces (excluding `mach_msg` and shortcut RPCs).
- **Important symbols/config**:
  - Port identity helpers: `mach_reply_port`, `mach_thread_self`, `(mach_task_self)`, `(mach_host_self)`
  - Scheduling/trap calls: `swtch`, `swtch_pri`, `thread_switch`, `evc_wait`
  - Debug console trap: `mach_print`
  - Include guard appears as `#ifndef _MACH_MACH_TRAPS_H` but `#define _MACH_MACH_TRAPS_H_ 1` (name mismatch).
- **Dependencies**: `<mach/port.h>`, `<mach/message.h>` (`mach_msg_timeout_t`), `<mach/kern_return.h>`.
- **Integration role**: Public syscall surface used by low-level runtime, thread/task management code, and IPC-adjacent infrastructure.
- **Risks**:
  - Guard macro mismatch can allow multiple inclusion in some compile paths.
  - `(mach_task_self)` and `(mach_host_self)` declarations intentionally dodge macros from `<mach_init.h>`; include-order mistakes can still confuse users.
  - Scheduler semantics (`swtch*`, `thread_switch`) are subtle and easy to misuse.
- **Study notes**:
  - Distinguish boolean-return traps (`swtch*`) vs `kern_return_t` error-return traps.
  - `thread_switch` option semantics depend on constants from `<mach/thread_switch.h>` (not included here).

---

### `sources/base-system/glibc/mach/mach/mig_support.h`
- **Purpose**: Support API for MiG-generated client/server stubs (init, memory helpers, reply-port handling, message reply setup, string/memory helpers).
- **Important symbols/config**:
  - Initialization: `__mig_init`, `mig_init`
  - VM alloc wrappers: `__mig_allocate`, `mig_allocate`, `__mig_deallocate`, `mig_deallocate`
  - Reply port lifecycle: `__mig_get_reply_port`, `__mig_put_reply_port`, `__mig_dealloc_reply_port` (+ non-`__` aliases)
  - Reply framing: `__mig_reply_setup`, `mig_reply_setup`
  - Utility helpers: `mig_strncpy`, `__mig_strncpy`, `__mig_memcpy`, `__mig_strlen`
- **Dependencies**: `<mach/std_types.h>`, `<mach/message.h>`, `<sys/types.h>`, `<string.h>`.
- **Integration role**: Runtime glue layer that MiG stubs call to manage per-thread reply ports, message buffer setup, and VM-backed buffer lifecycle.
- **Risks**:
  - Port leaks or stale reply ports if `get/put/dealloc` discipline is violated.
  - VM allocation/deallocation wrappers hide task/ANYWHERE assumptions; incorrect ownership can leak address space.
  - Dual symbol sets (`mig_*` and `__mig_*`) can create linking/versioning confusion if mixed incorrectly.
- **Study notes**:
  - Naming suggests public aliases plus internal/glibc-private entry points.
  - Critical for understanding generated MiG code behavior; inspect generated stubs next to see exact call patterns.

