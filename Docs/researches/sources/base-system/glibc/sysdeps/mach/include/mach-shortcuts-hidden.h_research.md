# Research: sources/base-system/glibc/sysdeps/mach/include/mach-shortcuts-hidden.h

Source group: `group-002808-c09872e1712d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/mach/include/lock-intern.h`

- **Purpose:** Mach-specific glibc wrapper that augments `<mach/lock-intern.h>` with glibc internal hidden prototypes for spinlock/mutex helpers.
- **Important symbols/config:** `libc_hidden_proto` declarations for `__spin_*` and `__mutex_*`; gated by `_ISOMAC` so these stay internal to libc builds.
- **Dependencies:** Depends on `<mach/lock-intern.h>` and glibc visibility macro support (`libc_hidden_proto`).
- **Integration role:** Ensures internal lock routines are resolved with hidden visibility (typically avoiding external PLT-style linkage inside libc).
- **Risks:** If Mach header symbols drift, hidden declarations can desync from real prototypes; wrapper guard pattern relies upstream guard behavior.
- **Study notes:** Confirm where these functions are defined (likely Mach sysdeps lock code) and how hidden visibility is mapped in glibc build flags.

## `sources/base-system/glibc/sysdeps/mach/include/mach-shortcuts-hidden.h`

- **Purpose:** Internal-visibility companion for `mach-shortcuts` APIs used by glibc on Mach systems.
- **Important symbols/config:** Hidden prototypes for task/vm/port/thread operations (`__task_create`, `__vm_allocate`, `__mach_port_*`, etc.); `_ISOMAC` exclusion.
- **Dependencies:** `<mach-shortcuts.h>` plus glibc internal symbol-visibility machinery.
- **Integration role:** Central place to mark frequent Mach syscall-wrapper shortcuts as hidden for libc-internal calls.
- **Risks:** Large API surface increases maintenance burden; mismatched signatures across Mach variants could cause subtle build/runtime issues.
- **Study notes:** Track which translation units include this header and whether all listed wrappers are consistently prefixed and implemented.

## `sources/base-system/glibc/sysdeps/mach/include/mach.h`

- **Purpose:** Mach header shim in glibc sysdeps layer; extends the system `mach.h` with internal hidden declarations.
- **Important symbols/config:** `#include_next <mach.h>` plus `<mach-shortcuts-hidden.h>`; hidden prototypes for `__mach_msg_destroy` and `__mach_msg`; `_ISOMAC` gating.
- **Dependencies:** System Mach header resolution via `include_next`, and local `mach-shortcuts-hidden.h`.
- **Integration role:** Aggregates core Mach messaging internals and shortcut hidden declarations through a single include path for libc Mach code.
- **Risks:** `include_next` behavior depends on include path ordering; wrong order can pull incorrect header versions.
- **Study notes:** Verify include-chain ordering in glibc build system for Mach targets and where `__mach_msg*` wrappers are provided.

## `sources/base-system/glibc/sysdeps/mach/include/mach_error.h`

- **Purpose:** Minimal wrapper around system `mach_error.h` adding libc-internal hidden declaration.
- **Important symbols/config:** `libc_hidden_proto (mach_error_type)` under non-`_ISOMAC`.
- **Dependencies:** `#include_next <mach_error.h>` and glibc hidden-proto macro support.
- **Integration role:** Makes `mach_error_type` available as an internal hidden symbol for libc-side callers.
- **Risks:** If upstream declaration changes type/prototype shape, hidden declaration mismatch can break compilation or call correctness.
- **Study notes:** Check whether `mach_error_type` is function vs data symbol on target Mach environment and how glibc expects to bind it.

