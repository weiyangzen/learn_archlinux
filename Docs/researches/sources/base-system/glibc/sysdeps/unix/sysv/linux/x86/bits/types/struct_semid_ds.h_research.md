# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/x86/bits/types/struct_semid_ds.h

Source group: `group-003205-c4f7c001819f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/x86/bits/types/struct_semid_ds.h`

### Purpose
Defines the x86/Linux glibc layout of `struct semid_ds`, the System V semaphore-set metadata structure exposed via `<sys/sem.h>` (used by `semctl`, `semop`-related state reporting).

### Important symbols and configuration
- Include guard enforcement:
  - Fails compilation unless included through `<sys/sem.h>` (`#ifndef _SYS_SEM_H ... #error`).
- Main type:
  - `struct semid_ds`.
- Feature switch:
  - `#ifdef __USE_TIME64_REDIRECTS`
    - Uses `<bits/types/struct_semid64_ds_helper.h>` instead of inline fields.
  - `#else`
    - Defines explicit fields, including split/high parts for time values:
      - `struct ipc_perm sem_perm`
      - `__time_t sem_otime`, `__syscall_ulong_t __sem_otime_high`
      - `__time_t sem_ctime`, `__syscall_ulong_t __sem_ctime_high`
      - `__syscall_ulong_t sem_nsems`
      - reserved tail fields `__glibc_reserved3`, `__glibc_reserved4`

### Dependencies
- Logical/public dependency: `<sys/sem.h>` (required include entrypoint).
- Type dependencies expected from surrounding headers:
  - `struct ipc_perm`
  - `__time_t`
  - `__syscall_ulong_t`
- Conditional helper dependency:
  - `<bits/types/struct_semid64_ds_helper.h>` when time64 redirects are enabled.

### Integration role
This is an ABI-sensitive per-architecture definition under glibc `sysdeps` for x86. It bridges user-space API expectations and kernel/syscall-compatible data layout for SysV semaphore control structures.

### Risks / caveats
- ABI/layout fragility: reordering/changing fields would break binary compatibility.
- Time handling complexity: dual-path (`__USE_TIME64_REDIRECTS` vs legacy layout) increases risk of mismatch across compile/runtime expectations.
- Direct include misuse is intentionally blocked; bypassing `<sys/sem.h>` risks incomplete prerequisite type setup.

### Study notes
- Compare this x86 variant with other architectures’ `struct_semid_ds.h` to see layout divergences.
- Track where `__USE_TIME64_REDIRECTS` is set in glibc feature logic to understand when helper-based layout is active.
- Review `struct_semid64_ds_helper.h` next to understand the time64-expanded form and mapping semantics.

