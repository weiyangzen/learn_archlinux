# Research: sources/base-system/glibc/sysdeps/hurd/include/hurd.h

Source group: `group-002708-9f2f35570761`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/hurd/include/hurd.h`

### Purpose
Hurd-specific wrapper header around the generic `hurd.h` (`#include_next <hurd.h>`) that adds libc-internal declarations and a cancellation-safe port-usage helper macro for glibc-on-Hurd builds.

### Important symbols / configuration
- `void _hurd_libc_proc_init (char **argv);`
  - Declares a libc-side process initialization hook using argv.
- `__USEPORT_CANCEL(which, expr)`
  - Expands to `HURD_PORT_USE_CANCEL (&_hurd_ports[INIT_PORT_##which], (expr))`.
  - Similar intent to `__USEPORT`, but explicitly uses a cancel-safe path and cleans FD on cancellation (per comment).
- `_ISOMAC` guard
  - Internal libc symbols are only exposed when `_ISOMAC` is not defined.
- `libc_hidden_proto(...)` for:
  - `_hurd_exec_paths`
  - `_hurd_init`
  - `_hurd_libc_proc_init`
  - `__hurd_thread_self`
  - Marks these as hidden/internal in libc symbol handling.
- `extern thread_t __hurd_thread_self (void);`
  - Thread-self accessor with Hurd/Mach thread type.

### Dependencies
- Depends on upstream `hurd.h` via `#include_next`.
- Uses Hurd/Mach port/thread types and macros:
  - `HURD_PORT_USE_CANCEL`
  - `_hurd_ports`
  - `INIT_PORT_*` token-pasted constants
  - `thread_t`
- Uses glibc internal visibility machinery: `libc_hidden_proto`.

### Integration role
- Bridges generic Hurd interfaces and glibc internal runtime setup.
- Centralizes internal declarations needed by libc Hurd sysdeps without exporting them as public API.
- Provides a standard pattern for cancellation-safe access to init ports.

### Risks / attention points
- Macro token pasting (`INIT_PORT_##which`) is brittle if `which` values are inconsistent with enum/define names.
- Cancellation behavior is subtle; misuse could still leak resources if callers bypass `__USEPORT_CANCEL`.
- `_ISOMAC` split means build-context differences can hide needed prototypes if include order/config is wrong.

### Study notes
- Trace actual definitions/usages of `_hurd_ports`, `INIT_PORT_*`, and `HURD_PORT_USE_CANCEL` to confirm lifecycle guarantees.
- Compare `__USEPORT_CANCEL` call sites against plain `__USEPORT` usage for cancellation-safety coverage.
- Locate implementations of `_hurd_libc_proc_init`, `_hurd_init`, and `__hurd_thread_self` to map startup/thread model interactions.

