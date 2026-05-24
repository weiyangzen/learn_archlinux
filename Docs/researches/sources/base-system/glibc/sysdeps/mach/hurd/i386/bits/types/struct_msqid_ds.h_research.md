# Research: sources/base-system/glibc/sysdeps/mach/hurd/i386/bits/types/struct_msqid_ds.h

Source group: `group-002798-9acff90e9f27`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/mach/hurd/i386/bits/types/struct_flock.h`

**Purpose**
Defines `struct flock` (and optionally `struct flock64`) for GNU Hurd on i386, used as the `fcntl()` lock argument (`F_GETLK`, `F_SETLK`, `F_SETLKW`) for advisory byte-range file locks.

**Important symbols / configuration**
- `struct flock` fields:
  - `l_type` (`F_RDLCK` / `F_WRLCK` / `F_UNLCK`)
  - `l_whence` (seek base for `l_start`)
  - `l_start`, `l_len` (offset + span; `l_len == 0` => to EOF)
  - `l_pid` (lock owner PID)
- ABI switches:
  - `__USE_FILE_OFFSET64`: makes `struct flock` use `__off64_t` for offsets.
  - `__USE_LARGEFILE64`: exposes separate `struct flock64`.

**Dependencies**
- Includes `<sys/types.h>` for `__off_t`, `__off64_t`, `__pid_t`.
- Semantically tied to `fcntl` command constants from `<fcntl.h>`.

**Integration role**
Machine-specific layout under `sysdeps/mach/hurd/i386`; participates in glibc’s per-arch ABI contract so user-space and kernel/Hurd interfaces agree on lock struct layout and field widths.

**Risks**
- Offset-width mismatch (`_FILE_OFFSET_BITS`/feature macro differences) can break binary compatibility or lock range correctness.
- i386-specific packing/layout means cross-arch assumptions are unsafe.

**Study notes**
- Compare with other arch variants to understand ABI differences.
- Verify how `<fcntl.h>` selects this bits header and how large-file mode is enabled in builds.

---

### FILE: `sources/base-system/glibc/sysdeps/mach/hurd/i386/bits/types/struct_msqid_ds.h`

**Purpose**
Defines SysV message-queue descriptor `struct msqid_ds` for GNU Hurd i386.

**Important symbols / configuration**
- Include guard contract:
  - Errors unless included via `<sys/msg.h>` (`_SYS_MSG_H` must be set).
- Core fields:
  - `msg_perm` (`struct ipc_perm`) permissions/ownership.
  - Message chain internals: `__msg_first`, `__msg_last`.
  - Timestamps: `msg_stime`, `msg_rtime`, `msg_ctime` (`__time_t`).
  - Wait queues: `__wwait`, `__rwait` (commented as unknown/opaque).
  - Queue usage/limits: `__msg_cbytes`, `msg_qnum`, `msg_qbytes`.
  - Last sender/receiver PIDs: `msg_lspid`, `msg_lrpid`.

**Dependencies**
- Includes `<bits/types/time_t.h>`.
- Relies on externally defined IPC types: `ipc_perm`, `msgqnum_t`, `msglen_t`, `__ipc_pid_t`, and opaque structs (`msg`, `__wait_queue`), typically provided through SysV IPC headers.

**Integration role**
Represents kernel-visible message queue metadata exchanged through SysV IPC APIs (`msgctl`, etc.), with Hurd/i386-specific field layout.

**Risks**
- Contains internal pointers (`__msg_*`, wait queues); misuse as portable/public stable internals is unsafe.
- `unsigned short int __msg_cbytes` may imply size-limit constraints for that specific field representation.
- Time/PID type width changes across ABIs can affect compatibility.

**Study notes**
- Trace where `msgctl(IPC_STAT/IPC_SET)` maps to these fields in Hurd glue code.
- Confirm how glibc treats pointer fields for user-visible vs kernel/internal compatibility.

---

### FILE: `sources/base-system/glibc/sysdeps/mach/hurd/i386/bits/types/struct_shmid_ds.h`

**Purpose**
Defines SysV shared-memory descriptor `struct shmid_ds` for GNU Hurd i386.

**Important symbols / configuration**
- Include guard contract:
  - Must come via `<sys/shm.h>` (`_SYS_SHM_H` required).
- Key fields:
  - `shm_perm` (`struct ipc_perm`) permissions.
  - `shm_segsz` (`size_t`) segment size in bytes.
  - Timestamps: `shm_atime`, `shm_dtime`, `shm_ctime`.
  - Creator/last-op PIDs: `shm_cpid`, `shm_lpid`.
  - Attach count: `shm_nattch`.
  - Hurd-internal-ish memory bookkeeping:
    - `__shm_npages`
    - `__shm_pages` (frame pointer array)
    - `__attaches` (`__vm_area_struct` list/pointer).

**Dependencies**
- Includes `<bits/types/time_t.h>`.
- Depends on IPC and SHM scalar types (`ipc_perm`, `shmatt_t`, `__ipc_pid_t`) from surrounding SysV IPC headers.

**Integration role**
Defines shared-memory control block shape used by SysV SHM operations (`shmctl`, status reporting) with Hurd/i386-specific ABI layout.

**Risks**
- Internal pointer members (`__shm_pages`, `__attaches`) are non-portable and should not be assumed meaningful across environments.
- Architecture-specific type widths (`size_t`, `__time_t`, PID types) can alter structure size/alignment expectations.
- Misinterpreting `__shm_npages` vs `shm_segsz` may cause accounting bugs in tooling.

**Study notes**
- Compare with Linux `shmid_ds` to identify Hurd-specific extensions.
- Check how compatibility layers serialize/validate these internal pointer-related fields for user-space IPC queries.

