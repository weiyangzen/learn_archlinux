# Research: sources/base-system/glibc/sysdeps/hurd/include/sys/sem.h

Source group: `group-002710-29eb55bf73a1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/hurd/include/sys/msg.h`
- **Purpose**: Hurd-specific `sys/msg.h` shim that forwards directly to `<sysvipc/sys/msg.h>`.
- **Important symbols/configuration**: This file defines no symbols itself; message-queue types/macros/functions come from the included SysV IPC header.
- **Dependencies**: Compile-time dependency on `sysvipc/sys/msg.h`.
- **Integration role**: Part of glibc’s `sysdeps/hurd` include layering, mapping standard `sys/*` include paths to the SysV IPC implementation used for Hurd builds.
- **Risks**: If `sysvipc/sys/msg.h` changes ABI/API exposure, this wrapper inherits it fully; no local guardrails or compatibility logic here.
- **Study notes**: To understand actual behavior or exported interfaces, inspect `sysvipc/sys/msg.h` and related implementation files, not this wrapper.

### `sources/base-system/glibc/sysdeps/hurd/include/sys/sem.h`
- **Purpose**: Hurd-specific forwarding header for System V semaphores, redirecting to `<sysvipc/sys/sem.h>`.
- **Important symbols/configuration**: No local definitions; semaphore constants, structs, and APIs are sourced entirely from the included header.
- **Dependencies**: Compile-time dependency on `sysvipc/sys/sem.h`.
- **Integration role**: Maintains expected `#include <sys/sem.h>` surface while reusing shared SysV IPC header content in the Hurd sysdeps tree.
- **Risks**: Any mismatch between Hurd expectations and shared SysV IPC header contents will surface here because this layer is a pure pass-through.
- **Study notes**: Follow into `sysvipc/sys/sem.h` for real interface details and any conditional feature macros.

### `sources/base-system/glibc/sysdeps/hurd/include/sys/shm.h`
- **Purpose**: Hurd-specific shim for shared-memory SysV IPC header inclusion via `<sysvipc/sys/shm.h>`.
- **Important symbols/configuration**: No direct symbols/macros defined in this file; all come from the target SysV IPC header.
- **Dependencies**: Compile-time dependency on `sysvipc/sys/shm.h`.
- **Integration role**: Provides the canonical `sys/shm.h` include path in Hurd while delegating definitions to the SysV IPC header subtree.
- **Risks**: Zero local adaptation means portability/compatibility issues must be solved upstream (in `sysvipc/sys/shm.h` or build configuration), not here.
- **Study notes**: Treat this as an include-routing node; deeper research should focus on the included header and Hurd-specific syscall/backend bindings.

