# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/s390/bits/struct_stat.h

Source group: `group-003172-03ce13c18269`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/s390/bits/elfclass.h`
- **Purpose:** Defines native ELF class for Linux/s390 and `Elf_Symndx` ABI detail for this arch.
- **Important symbols/configuration:** `__ELF_NATIVE_CLASS` maps to `__WORDSIZE`; `Elf_Symndx` is `uint64_t` (s390 special case for `.hash` symbol index entries).
- **Dependencies:** Must come via `<link.h>` (`_LINK_H` check); includes `<bits/wordsize.h>`.
- **Integration role:** Feeds dynamic linker / ELF consumers with architecture-correct class and symbol index type.
- **Risks:** Wrong include path or wrong `Elf_Symndx` width would break ABI compatibility in symbol resolution tooling/runtime.
- **Study notes:** The comment documents an s390-64 exception versus common ELF hash expectations.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/s390/bits/fcntl.h`
- **Purpose:** s390-specific `fcntl` constants and lock structs layered on Linux generic definitions.
- **Important symbols/configuration:** `__O_LARGEFILE=0`; `F_GETLK64/F_SETLK64/F_SETLKW64`; `struct flock`; optional `struct flock64` under `__USE_LARGEFILE64`; POSIX fadvise extras `__POSIX_FADV_DONTNEED=6`, `__POSIX_FADV_NOREUSE=7`.
- **Dependencies:** Must come via `<fcntl.h>` (`_FCNTL_H` check); includes `<bits/wordsize.h>` and `<bits/fcntl-linux.h>`.
- **Integration role:** Defines file-locking ABI and large-file behavior used by libc wrappers and user code.
- **Risks:** Layout mismatch in `flock`/`flock64` or incorrect feature-macro use can cause syscall argument incompatibility.
- **Study notes:** File states offsets are always 64-bit on this target, so “64” ops are compatibility aliases, not distinct ABI.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/s390/bits/hwcap.h`
- **Purpose:** Publishes s390 `AT_HWCAP` bit masks for runtime CPU feature detection.
- **Important symbols/configuration:** `HWCAP_S390_*` bit definitions (e.g., `VX`, `NNPA`, `SIE`), plus compatibility aliases (`HWCAP_S390_VXRS`, `..._BCD`, `..._EXT`).
- **Dependencies:** Must come via `<sys/auxv.h>` (`_SYS_AUXV_H` check).
- **Integration role:** Used with `getauxval(AT_HWCAP)` to gate optimized code paths in libc/apps.
- **Risks:** Kernel/glibc bit drift would cause wrong feature detection; comments explicitly warn these are not STORE FACILITY LIST bits.
- **Study notes:** Header preserves old `HWCAP_S390_` prefix for ABI/source compatibility despite kernel macro-prefix shortening.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/s390/bits/procfs.h`
- **Purpose:** Provides procfs ELF register type aliases for s390.
- **Important symbols/configuration:** `elf_greg_t`, `ELF_NGREG`, `elf_gregset_t`, `elf_fpreg_t`, `elf_fpregset_t`.
- **Dependencies:** Must come via `<sys/procfs.h>` (`_SYS_PROCFS_H` check); includes `<sys/ucontext.h>`.
- **Integration role:** Bridges ucontext register types to procfs/ELF-core interfaces expected by debuggers and tooling.
- **Risks:** Any mismatch with kernel/userland register set expectations can break core dump/debug interoperability.
- **Study notes:** Pure typedef bridge layer; no new structs/constants beyond aliases.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/s390/bits/rseq.h`
- **Purpose:** Defines s390 restartable-sequences abort signature constant.
- **Important symbols/configuration:** `RSEQ_SIG 0xB2FF0FFF` (trap4 encoding).
- **Dependencies:** Must come via `<sys/rseq.h>` (`_SYS_RSEQ_H` check).
- **Integration role:** Required marker before rseq abort handlers so kernel/userspace agree on critical section abort protocol.
- **Risks:** Incorrect signature breaks rseq correctness; architecture instruction choice also impacts tooling/speculation behavior (noted in comments).
- **Study notes:** Comment explains why `trap4` is chosen and expected to raise a special-operation exception on Linux/s390.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/s390/bits/sigaction.h`
- **Purpose:** Defines s390 `struct sigaction`, signal-action flags, and `sigprocmask` mode constants.
- **Important symbols/configuration:** Unionized handler fields under POSIX/XOPEN feature macros; `sa_flags`, `sa_restorer`, `sa_mask`; flags like `SA_SIGINFO`, `SA_RESTART`, `SA_NODEFER`, `SA_RESETHAND`, misc aliases.
- **Dependencies:** Included via `<signal.h>` (`_SIGNAL_H` check); feature-test macros control exposed fields/flags.
- **Integration role:** Core ABI contract for signal installation and behavior in libc and applications.
- **Risks:** Struct layout/flag-value mismatch is high-impact ABI break; conditional members depend on consistent feature macro usage.
- **Study notes:** Contains reserved field `__glibc_reserved0`, indicating ABI padding/compat constraints.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/s390/bits/statfs.h`
- **Purpose:** Defines filesystem statistics structs for s390 (`statfs`, optional `statfs64`).
- **Important symbols/configuration:** Counter type selection via `__USE_FILE_OFFSET64`; explicit capability macros `_STATFS_F_NAMELEN`, `_STATFS_F_FRSIZE`, `_STATFS_F_FLAGS`.
- **Dependencies:** Must come via `<sys/statfs.h>` (`_SYS_STATFS_H` check); includes `<bits/types.h>`.
- **Integration role:** ABI for `statfs`-family syscalls/wrappers and user-space FS capacity metadata.
- **Risks:** Type-width or feature-macro misalignment can truncate counts or misinterpret struct layout.
- **Study notes:** Presence of both `statfs` and `statfs64` is feature-macro gated even though this arch often uses matching 64-bit underlying types.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/s390/bits/struct_stat.h`
- **Purpose:** s390 definition of `struct stat` and `struct stat64` for `<sys/stat.h>/<fcntl.h>` consumers.
- **Important symbols/configuration:** File identity/ownership fields, size/block fields, nanosecond timestamps (`timespec` under `__USE_XOPEN2K8`, otherwise sec+nsec split), reserved padding, feature macros `_STATBUF_ST_BLKSIZE`, `_STATBUF_ST_RDEV`, `_STATBUF_ST_NSEC`.
- **Dependencies:** Inclusion allowed only through `_SYS_STAT_H` or `_FCNTL_H`; includes `<bits/wordsize.h>`.
- **Integration role:** Fundamental file metadata ABI used across libc FS APIs.
- **Risks:** Very high ABI sensitivity: member order, type widths, and feature-macro-dependent timestamp representation must match kernel/userspace expectations.
- **Study notes:** Comment says `stat64` is “same shape as stat,” but it still explicitly uses widened typedefs (`__ino64_t`, `__blkcnt64_t`) where applicable.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/s390/bits/typesizes.h`
- **Purpose:** Central mapping of public/internal typedef families (`*_t`) to concrete base types for Linux/s390.
- **Important symbols/configuration:** `__XXX_T_TYPE` macro matrix (dev/ino/off/time/rlim/fs counts/etc.), syscall scalar types, `__FD_SETSIZE=1024`, and ABI-equivalence markers (`__OFF_T_MATCHES_OFF64_T`, `__INO_T_MATCHES_INO64_T`, `__RLIM_T_MATCHES_RLIM64_T`, `__STATFS_MATCHES_STATFS64`, `__KERNEL_OLD_TIMEVAL_MATCHES_TIMEVAL64`).
- **Dependencies:** Must come via `<sys/types.h>` (`_BITS_TYPES_H` check); consumed by `<bits/types.h>`.
- **Integration role:** Low-level ABI contract propagating into many libc headers/structs/syscall wrappers.
- **Risks:** Any change here cascades widely (binary compatibility, syscall argument sizing, struct layouts).
- **Study notes:** Includes historical note about `__SSIZE_T_TYPE` on old s390-32; current file is tuned for s390-64-only reality.

