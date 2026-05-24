# Research: sources/base-system/glibc/misc/sys/single_threaded.h

Source group: `group-002473-b3fd0058d67a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/misc/sys/auxv.h`
- **Purpose:** Public declaration for reading ELF auxiliary vector entries via `getauxval`.
- **Important symbols/config:** `getauxval(unsigned long __type) -> unsigned long`; returns `0` and sets `errno=ENOENT` when type is absent.
- **Dependencies:** `<elf.h>` (auxv types/keys), `<sys/cdefs.h>` (`__THROW`, decl wrappers), `<bits/hwcap.h>` (hardware capability constants used with auxv).
- **Integration role:** Thin ABI header used by runtime/feature-detection code (CPU caps, page size, random seed pointer, etc.).
- **Risks:** Return value `0` is ambiguous (valid value vs missing key), so callers must check `errno`.
- **Study notes:** Pair with `AT_*` constants and hwcap bits to understand real call sites.

### `sources/base-system/glibc/misc/sys/cdefs.h`
- **Purpose:** Core glibc compiler/ABI compatibility macro layer used by nearly all libc headers.
- **Important symbols/config:**  
  `__BEGIN_DECLS/__END_DECLS`, `__THROW/__NTH`, `__REDIRECT*`, attribute wrappers (`__attribute_*`), branch prediction (`__glibc_likely/unlikely`), fortify machinery (`__glibc_fortify*`, clang/gcc split), inline policy (`__extern_inline`, `__fortify_function`), long-double redirection (`__LDBL_REDIR*`), access/dealloc attributes (`__attr_access`, `__attr_dealloc`).
- **Dependencies:** `<features.h>` plus `bits/*` capability headers (`wordsize`, `long-double`) and compiler builtins/macros.
- **Integration role:** Governs function declarations, symbol aliasing, hardening, and cross-compiler behavior for the entire libc public surface.
- **Risks:** Preprocessor complexity is high; wrong feature/compiler macro combinations can silently change ABI, symbol names, fortify behavior, or inline semantics.
- **Study notes:** Read in clusters: (1) throw/decl macros, (2) attribute wrappers, (3) fortify path, (4) redirect/ldbl ABI redirection.

### `sources/base-system/glibc/misc/sys/dir.h`
- **Purpose:** Legacy compatibility shim for old BSD-style directory header usage.
- **Important symbols/config:** `#define direct dirent`.
- **Dependencies:** `<dirent.h>` (real API).
- **Integration role:** Lets old code including `<sys/dir.h>` compile against modern `dirent` interfaces.
- **Risks:** Macro aliasing can hide type origin and clash with user identifiers named `direct`.
- **Study notes:** Prefer `<dirent.h>` directly in modern code.

### `sources/base-system/glibc/misc/sys/file.h`
- **Purpose:** BSD-style file-locking/seek compatibility header.
- **Important symbols/config:** `L_SET/L_INCR/L_XTND` seek aliases; `LOCK_SH/LOCK_EX/LOCK_UN/LOCK_NB`; `flock(int fd, int operation)`.
- **Dependencies:** `<fcntl.h>` (indirectly for file constants), `<features.h>`, cdefs via feature chain.
- **Integration role:** Exposes advisory locking API and historical constants expected by older Unix code.
- **Risks:** `flock` semantics differ from `fcntl` locks; mixed usage can surprise portability/locking behavior.
- **Study notes:** Distinguish advisory whole-file `flock` from record locks (`fcntl`).

### `sources/base-system/glibc/misc/sys/ioctl.h`
- **Purpose:** Public `ioctl` declaration and ioctl-related constants/types inclusion point.
- **Important symbols/config:** Includes `<bits/ioctls.h>`, `<bits/ioctl-types.h>`, `<sys/ttydefaults.h>`; declares `ioctl(...)`; time64 redirect to `__ioctl_time64` under `__USE_TIME64_REDIRECTS`.
- **Dependencies:** feature macros, redirect macros from cdefs, arch-specific `bits/*` headers.
- **Integration role:** Bridges generic user code to architecture/kernel-specific ioctl request space and ABI selection.
- **Risks:** Varargs + request-dependent argument typing is error-prone; incorrect request/arg pair can cause UB.
- **Study notes:** Always validate request code contract and struct layout for target architecture.

### `sources/base-system/glibc/misc/sys/mman.h`
- **Purpose:** Memory mapping/protection/locking/shared-memory API declarations.
- **Important symbols/config:** `MAP_FAILED`; `mmap/mmap64`, `munmap`, `mprotect`, `msync`, `madvise/posix_madvise`, `mlock*`, `mincore`, GNU `mremap`, `shm_open/shm_unlink`; file-offset and large-file conditional redirects.
- **Dependencies:** `<bits/mman.h>`, `<bits/mman_ext.h>`, type defs from `<bits/types.h>` and `<stddef.h>`, redirect macros.
- **Integration role:** Primary userspace VMA control interface; combines POSIX, GNU, and Linux-oriented extensions.
- **Risks:** Feature macros alter visible prototypes (`off_t` width, 64-bit redirects); `MAP_FIXED` and locking calls have safety/perf pitfalls.
- **Study notes:** Track three axes when reading call sites: address policy (`MAP_*`), protection (`PROT_*`), persistence/sync semantics (`msync`, shared vs private).

### `sources/base-system/glibc/misc/sys/param.h`
- **Purpose:** Legacy Unix parameter/limit compatibility layer.
- **Important symbols/config:** BSD aliases (`NBBY`, `MAXPATHLEN`, `NOFILE`, etc.), magic constants (`NOGROUP`, `NODEV`, `DEV_BSIZE`), bit macros (`setbit/clrbit/isset/isclr`), arithmetic helpers (`howmany`, `roundup`, `powerof2`), `MIN/MAX`.
- **Dependencies:** `<limits.h>`, `<sys/types.h>`, `<endian.h>`, `<signal.h>`, `<bits/param.h>`.
- **Integration role:** Keeps older BSD-ish code compiling with glibc by mapping historic names/macros.
- **Risks:** Macro helpers evaluate arguments multiple times; `MIN/MAX/roundup` can trigger side effects if used with expressions.
- **Study notes:** Prefer safer inline/static alternatives in new code; treat this header as compatibility, not modern API design.

### `sources/base-system/glibc/misc/sys/queue.h`
- **Purpose:** Macro-only intrusive container toolkit (LIST, SLIST, STAILQ, SIMPLEQ, TAILQ, CIRCLEQ).
- **Important symbols/config:** Type-declaration macros (`*_HEAD`, `*_ENTRY`), mutation/traversal macros (`*_INSERT_*`, `*_REMOVE`, `*_FOREACH`, concat/reverse helpers).
- **Dependencies:** None beyond C preprocessor/C syntax; purely header macros.
- **Integration role:** Provides allocation-agnostic linked container patterns widely used in BSD-derived code.
- **Risks:** No type/function safety beyond macro expansion; argument side effects and pointer misuse can corrupt structures silently.
- **Study notes:** Best learned by one family at a time; TAILQ usually offers best ergonomics for bidirectional queues.

### `sources/base-system/glibc/misc/sys/select.h`
- **Purpose:** Defines `fd_set` and declares `select`/`pselect`.
- **Important symbols/config:** `fd_set`, `FD_SETSIZE`, `FD_SET/FD_CLR/FD_ISSET/FD_ZERO`; time64 redirects (`select->__select64`, `pselect->__pselect64`); fortify include `<bits/select2.h>`.
- **Dependencies:** `bits/select.h`, time/signal type headers, feature/test macros.
- **Integration role:** Legacy readiness-multiplexing interface used across POSIX codebases.
- **Risks:** `FD_SETSIZE` hard limit and O(nfds) scaling; out-of-range FD operations are a common bug class.
- **Study notes:** Compare with `poll/epoll` for scalability; still essential for portability and low-FD control paths.

### `sources/base-system/glibc/misc/sys/single_threaded.h`
- **Purpose:** Exposes glibc runtime hint for single-thread fast paths.
- **Important symbols/config:** `extern char __libc_single_threaded`.
- **Dependencies:** `<features.h>` and cdefs wrappers.
- **Integration role:** Allows libraries/apps to gate lock-free or cheaper code paths when process is effectively single-threaded.
- **Risks:** It is a hint/state variable, not a synchronization primitive; incorrect assumptions can introduce races.
- **Study notes:** Use only for optimization guards where fallback remains correct in multi-threaded execution.

### `sources/base-system/glibc/misc/sys/syslog.h`
- **Purpose:** Syslog priorities/facilities constants plus logging API declarations.
- **Important symbols/config:** Priority/facility macros (`LOG_*`, `LOG_PRI`, `LOG_FAC`, `LOG_MASK`, `LOG_UPTO`), options for `openlog`, APIs `openlog/closelog/syslog/vsyslog/setlogmask`, optional name tables under `SYSLOG_NAMES`.
- **Dependencies:** `<stdarg.h>`, `<bits/syslog-path.h>`, and fortify/long-double helper includes.
- **Integration role:** Standard userland interface to system logger with compile-time constants matching syslog daemon conventions.
- **Risks:** Format-string misuse risk in `syslog/vsyslog`; facility/priority packing can be misinterpreted if hand-crafted incorrectly.
- **Study notes:** Keep mask logic (`setlogmask`) and facility selection explicit to avoid noisy or dropped logs.

### `sources/base-system/glibc/misc/sys/sysmacros.h`
- **Purpose:** Device number extraction/composition API (`major`, `minor`, `makedev`) via GNU-prefixed implementations.
- **Important symbols/config:** `gnu_dev_major/minor/makedev` declarations (and optional extern inlines), public macros mapping `major/minor/makedev` to GNU names.
- **Dependencies:** `<bits/sysmacros.h>` template macros plus cdefs attributes/inline machinery.
- **Integration role:** Stable user-facing device-ID helpers while allowing internal implementation templating and inline control.
- **Risks:** Macro names can collide with legacy implementations if mixed headers/platform assumptions differ.
- **Study notes:** Use `<sys/sysmacros.h>` explicitly in modern code; avoid depending on incidental inclusion from other headers.

### `sources/base-system/glibc/misc/sys/uio.h`
- **Purpose:** Scatter/gather I/O and positional vector I/O declarations.
- **Important symbols/config:** `readv/writev`, `preadv/pwritev`, GNU `preadv2/pwritev2`, 64-bit/redirect variants (`*64`, `*64v2`), `UIO_MAXIOV` alias, access attributes for buffer/count validation hints.
- **Dependencies:** `struct iovec` from `<bits/types/struct_iovec.h>`, limits from `<bits/uio_lim.h>`, feature/offset macros.
- **Integration role:** Core high-throughput I/O ABI for vectored reads/writes and offset-based operations without lseek side effects.
- **Risks:** Count/offset variant confusion under feature macros; typographical inconsistencies in comments/param names reinforce need to trust prototypes, not comments.
- **Study notes:** Verify which symbols are visible under `__USE_MISC`, `__USE_GNU`, and file-offset mode in each TU.

### `sources/base-system/glibc/misc/sys/xattr.h`
- **Purpose:** Extended file attribute API declarations.
- **Important symbols/config:** Flags `XATTR_CREATE`/`XATTR_REPLACE` (unless kernel defs requested), full path/link/fd variants for set/get/list/remove (`setxattr`, `lsetxattr`, `fsetxattr`, etc.) with access attributes.
- **Dependencies:** `<sys/types.h>`, feature macros (`__USE_KERNEL_XATTR_DEFS` gate).
- **Integration role:** Userland interface for namespaced metadata on files/inodes.
- **Risks:** Buffer sizing pattern for `get/list` is two-step and easy to misuse; symlink-follow behavior differs between normal and `l*` variants.
- **Study notes:** Treat return sizes carefully and handle unsupported filesystems/namespace permissions robustly.

