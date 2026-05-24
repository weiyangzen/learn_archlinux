# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/microblaze/bits/struct_stat.h

Source group: `group-003111-b48dd79d1739`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/microblaze/bits/fcntl.h`
- **Purpose:** MicroBlaze/Linux `fcntl` bit/command ABI layer for glibc, defining open flags, lock commands, and `struct flock` layouts used by `<fcntl.h>`.
- **Important symbols/config:** `O_*` flags (`O_CREAT`, `O_TRUNC`, `O_SYNC`, etc.), internal `__O_*` flags (`__O_CLOEXEC`, `__O_PATH`, `__O_DIRECT`), lock ops (`F_GETLK`, `F_SETLK`, `F_SETLKW`, plus `*64`), lock types (`F_RDLCK`, `F_WRLCK`, `F_UNLCK`), `struct flock`/`struct flock64`.
- **Dependencies:** Guard requires inclusion via `<fcntl.h>`; relies on glibc internal scalar types (`__off_t`, `__off64_t`, `__pid_t`); appends shared Linux definitions via `<bits/fcntl-linux.h>`.
- **Integration role:** Pins architecture-specific constant values and structure ABI so user-space calls match Linux kernel expectations on MicroBlaze.
- **Risks:** Any constant mismatch breaks syscall behavior silently; dual `flock`/`flock64` paths increase compatibility surface; comments for `__F_SETOWN`/`__F_GETOWN` appear inverted vs names, which can mislead readers.
- **Study notes:** Treat this as ABI contract, not business logic; compare against kernel UAPI headers when auditing regressions.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/microblaze/bits/procfs.h`
- **Purpose:** Defines ELF register-set typedefs used by `sys/procfs.h` on MicroBlaze.
- **Important symbols/config:** `elf_greg_t`, `ELF_NGREG`, `elf_gregset_t`, `elf_fpregset_t`.
- **Dependencies:** Requires include through `<sys/procfs.h>`; depends on `struct user_regs_struct` and `struct user_fpregs_struct` being defined in included kernel/glibc context.
- **Integration role:** Bridges procfs/core-dump/debugger-facing register representations to architecture register structs.
- **Risks:** `ELF_NGREG` is derived from struct size; any underlying struct change alters exposed register count and can affect debugger/core tooling assumptions.
- **Study notes:** Key point is array semantics for `elf_gregset_t` are intentionally preserved for historical/tool compatibility.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/microblaze/bits/struct_stat.h`
- **Purpose:** MicroBlaze definition of `struct stat`/`stat64` ABI for `<sys/stat.h>` and `<fcntl.h>` consumers.
- **Important symbols/config:** Feature-switch matrix on `__USE_FILE_OFFSET64`, `__USE_LARGEFILE64`, `__USE_XOPEN2K8`, `__USE_TIME64_REDIRECTS`; timestamp fields (`st_atim` etc. vs legacy sec+nsec split); capability macros `_STATBUF_ST_BLKSIZE`, `_STATBUF_ST_RDEV`, `_STATBUF_ST_NSEC`.
- **Dependencies:** Pulls `<bits/struct_stat_time64_helper.h>` under time64 redirects; relies on many internal typedefs (`__ino_t`, `__off64_t`, `__blkcnt64_t`, etc.) and `struct timespec`.
- **Integration role:** Central ABI boundary for `stat*` syscalls and libc wrappers, ensuring source/ABI compatibility across large-file and time64 modes.
- **Risks:** High ABI fragility (field order/size/padding); multiple compile-time layouts raise incompatibility risk across differently built binaries; 32-bit default `time_t` pressure until time64 redirect path is used.
- **Study notes:** Read as a compatibility shim: same API name can map to distinct binary layouts depending on feature macros.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/microblaze/bits/timesize.h`
- **Purpose:** Declares default ABI `time_t` bit width for MicroBlaze glibc build.
- **Important symbols/config:** `#define __TIMESIZE 32`.
- **Dependencies:** Consumed by glibc time-related headers/config logic.
- **Integration role:** Global switch influencing whether compatibility redirects/wrappers are required for 64-bit time support.
- **Risks:** 32-bit `time_t` default implies Y2038 exposure unless time64 mechanisms are enabled at build/use sites.
- **Study notes:** This is a small but high-impact config constant; track alongside `__USE_TIME64_REDIRECTS` behavior.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/microblaze/bits/typesizes.h`
- **Purpose:** Defines underlying primitive mappings for libc public typedefs (`*_t`) on MicroBlaze.
- **Important symbols/config:** Macro mappings like `__DEV_T_TYPE`, `__INO_T_TYPE`, `__OFF_T_TYPE`, `__TIME_T_TYPE`, syscall word types, and compatibility markers (`__RLIM_T_MATCHES_RLIM64_T`, `__STATFS_MATCHES_STATFS64`, `__KERNEL_OLD_TIMEVAL_MATCHES_TIMEVAL64`), plus `__FD_SETSIZE`.
- **Dependencies:** Included via `<sys/types.h>` through `<bits/types.h>`; depends on base internal type macros (`__U32_TYPE`, `__SLONGWORD_TYPE`, etc.).
- **Integration role:** Foundation for cross-header ABI consistency: every struct in libc using these typedef families inherits these width/signedness decisions.
- **Risks:** Any width/sign mismatch cascades into syscall ABI breakage, structure layout drift, and subtle interoperability bugs.
- **Study notes:** Best read together with `bits/types.h` and architecture word-size assumptions; this file is the canonical type-width truth source for MicroBlaze.

