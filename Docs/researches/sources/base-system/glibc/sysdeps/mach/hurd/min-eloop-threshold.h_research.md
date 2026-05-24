# Research: sources/base-system/glibc/sysdeps/mach/hurd/min-eloop-threshold.h

Source group: `group-002789-c507a3e5d508`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/getsockopt.c`
- **Purpose/role:** Hurd `getsockopt` wrapper: RPCs to socket server, returns option bytes and actual size.
- **Key symbols/config:** `HURD_DPORT_USE`, `__socket_getopt`, `socklen_t *optlen`; handles out-of-line reply buffer (`buf != optval`).
- **Dependencies/risks/study notes:** Depends on Hurd FD/socket ports and Mach VM (`__vm_deallocate`). Risk is subtle length/memory ownership handling; study with `setsockopt`/`recvmsg` out-of-line conventions.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/getuid.c`
- **Purpose/role:** Implements `__getuid` using cached Hurd identity state.
- **Key symbols/config:** `_hurd_id`, `_hurd_check_ids`, `HURD_CRITICAL_BEGIN/END`, EINTR retry loop.
- **Dependencies/risks/study notes:** Depends on id cache coherence and lock discipline; returns `EGRATUITOUS` if no real uid. Study together with `set*uid` family.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/getxattr.c`
- **Purpose/role:** Path-based extended attribute read (`getxattr`).
- **Key symbols/config:** `__file_name_lookup`, `_hurd_xattr_get`, port deallocation.
- **Dependencies/risks/study notes:** Hurd xattr RPC bridge; straightforward error translation via `__hurd_fail`.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/group_member.c`
- **Purpose/role:** Checks if process belongs to a gid.
- **Key symbols/config:** `_hurd_id.gen.gids`, `_hurd_check_ids`, critical-section lock API, EINTR retry.
- **Dependencies/risks/study notes:** Correctness relies on ID cache lock + critical section to survive RPC interruption.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/hp-timing.h`
- **Purpose/role:** Declares no Hurd-specific high-precision timer support.
- **Key symbols/config:** Includes generic fallback `sysdeps/generic/hp-timing.h`.
- **Dependencies/risks/study notes:** Performance-sensitive code on Hurd inherits generic timing behavior.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/if_index.c`
- **Purpose/role:** Hurd implementations of `if_nametoindex`, `if_indextoname`, `if_nameindex`, and free helper.
- **Key symbols/config:** `SIOCGIFINDEX`, `SIOCGIFNAME`, pfinet RPC `__pfinet_siocgifconf`, server restart handling (`MIG_SERVER_DIED`).
- **Dependencies/risks/study notes:** Depends on socket + pfinet translator behavior. Risks: mixed ioctl/RPC error mappings, dynamic buffer ownership (`ifc.ifc_buf` VM dealloc).

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/ifreq.c`
- **Purpose/role:** Fetches interface list via pfinet for internal consumers.
- **Key symbols/config:** `_hurd_socket_server`, `__pfinet_siocgifconf`, validates `len % sizeof(struct ifreq)`.
- **Dependencies/risks/study notes:** Returns mmap/VM-backed buffer to caller. Notable likely inconsistency: retry path passes `(data_t *) ifreqs` instead of local `data` pointer style.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/ifreq.h`
- **Purpose/role:** Internal helper API for `ifreq` buffers.
- **Key symbols/config:** `__if_freereq` uses `__munmap(ifreqs, num_ifs * sizeof(struct ifreq))`.
- **Dependencies/risks/study notes:** Caller must track exact count to unmap correctly.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/init-first.c`
- **Purpose/role:** Core Hurd process/bootstrap initialization path for static and shared libc.
- **Key symbols/config:** `first_init`, `init`, `posixland_init`, `_dl_init_first`, `_hurd_stack_setup`, hook `_hurd_preinit_hook`, TLS guard setup, startup data parsing.
- **Dependencies/risks/study notes:** High-coupling file with loader, TLS, Mach init, Hurd startup protocol, and fork/stack transfer behavior. Major risk area for startup regressions.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/init-posix.c`
- **Purpose/role:** Reuses generic POSIX init implementation.
- **Key symbols/config:** Include-only shim to `posix/init-posix.c`.
- **Dependencies/risks/study notes:** Minimal Hurd-specific logic here.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/ioctl.c`
- **Purpose/role:** Full Hurd `ioctl` implementation via manual Mach message marshalling/unmarshalling.
- **Key symbols/config:** `_IOC_*` decoding, `IOC_MSGID`, typed/untyped Mach IPC paths, `_hurd_lookup_ioctl_handler`, `_hurd_ctty_output`, cancellation for `TIOCDRAIN`.
- **Dependencies/risks/study notes:** One of the most complex syscall shims; risks include ABI/type-check mismatches, alignment bugs, retry/cancellation semantics, and ENOTTY translation behavior.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/isatty.c`
- **Purpose/role:** Tests terminal-ness by querying controlling tty port.
- **Key symbols/config:** `__term_getctty`, `HURD_DPORT_USE`.
- **Dependencies/risks/study notes:** Treats success as tty; deallocates returned ctty id port.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/jmp-unwind.c`
- **Purpose/role:** Cleans Hurd thread resources when `longjmp` unwinds stack frames.
- **Key symbols/config:** `_JMPBUF_UNWINDS`, pointer demangling, `ss->preemptors`, `ss->active_resources`, `_hurd_userlink_unlink`.
- **Dependencies/risks/study notes:** Signal-state lock ordering is critical; bug here causes leaked/overfreed resources across nonlocal jumps.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/kernel-features.h`
- **Purpose/role:** Advertises assumed kernel features for conditional glibc codepaths.
- **Key symbols/config:** `#define __ASSUME_CLOSE_RANGE 1`.
- **Dependencies/risks/study notes:** Affects compile-time behavior elsewhere; correctness depends on Hurd actually supporting expected semantics.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/kill.c`
- **Purpose/role:** Implements `kill` with Hurd proc/task/msgport model.
- **Key symbols/config:** SIGKILL special-cased to `__task_terminate`; group signaling via `__proc_getpgrppids`; fallback direct task operations for unregistered msgports.
- **Dependencies/risks/study notes:** Complex race handling (task/msgport churn). Risky logic around partial delivery and ESRCH/EPERM semantics.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/lchmod.c`
- **Purpose/role:** `lchmod` (do not follow symlink) via `O_NOLINK`.
- **Key symbols/config:** `__file_name_lookup(..., O_NOLINK)`, `__file_chmod`.
- **Dependencies/risks/study notes:** Straight RPC wrapper with correct port cleanup.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/lchown.c`
- **Purpose/role:** `lchown` path wrapper with no symlink follow.
- **Key symbols/config:** `O_NOLINK`, `__file_chown`.
- **Dependencies/risks/study notes:** Direct mapping; errno from `__hurd_fail`.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/lgetxattr.c`
- **Purpose/role:** `lgetxattr` symlink-nonfollow variant.
- **Key symbols/config:** `O_NOLINK`, `_hurd_xattr_get`.
- **Dependencies/risks/study notes:** Same pattern as `getxattr`.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/libc-ldscript`
- **Purpose/role:** Static libc linker script composition.
- **Key symbols/config:** `GROUP ( libcrt.a libmachuser.a libhurduser.a )`.
- **Dependencies/risks/study notes:** Controls `-lc` resolution for static links on Hurd.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/libc_p-ldscript`
- **Purpose/role:** Profiling static libc linker script.
- **Key symbols/config:** `GROUP ( libcrt_p.a libmachuser_p.a libhurduser_p.a )`.
- **Dependencies/risks/study notes:** Mirrors non-profiling script for `-lc_p`.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/libc_sigaction.c`
- **Purpose/role:** Internal sigaction update path with Hurd signal-thread integration.
- **Key symbols/config:** `_hurd_sigstate_actions`, `critical_section_lock`, SIGCHLD+`SA_NOCLDSTOP` proc RPC, pending-signal poke via `__msg_sig_post`.
- **Dependencies/risks/study notes:** Synchronization-heavy; races here affect signal delivery guarantees.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/libhurduser.abilist`
- **Purpose/role:** ABI list placeholder (currently empty).
- **Key symbols/config:** none.
- **Dependencies/risks/study notes:** Empty file implies ABI export tracking may be defined elsewhere or pending.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/link.c`
- **Purpose/role:** `link` wrapper routed to common `linkat` helper.
- **Key symbols/config:** `__linkat_common(AT_FDCWD, ...)`.
- **Dependencies/risks/study notes:** Keeps behavior centralized in `linkat.c`.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/linkat.c`
- **Purpose/role:** Implements hard-link creation for `linkat` and shared helper.
- **Key symbols/config:** `__file_getlinknode`, `__file_name_split_at`, `__dir_link`, default `O_NOLINK` unless follow flag.
- **Dependencies/risks/study notes:** Cross-filesystem link semantics depend on translator cooperation and returned linknode port.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/linkat_common.h`
- **Purpose/role:** Declares `__linkat_common`.
- **Key symbols/config:** include guard `_LINKAT_COMMON_H`.
- **Dependencies/risks/study notes:** Tiny API glue.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/listen.c`
- **Purpose/role:** `listen` socket RPC wrapper.
- **Key symbols/config:** `__socket_listen`, `HURD_DPORT_USE`.
- **Dependencies/risks/study notes:** Error mapped with `__hurd_dfail`.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/listxattr.c`
- **Purpose/role:** list xattrs for path.
- **Key symbols/config:** `_hurd_xattr_list`.
- **Dependencies/risks/study notes:** Standard lookup + RPC + port cleanup.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/llistxattr.c`
- **Purpose/role:** non-follow symlink xattr list.
- **Key symbols/config:** `O_NOLINK`.
- **Dependencies/risks/study notes:** Mirror of `listxattr`.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/lremovexattr.c`
- **Purpose/role:** non-follow symlink xattr remove.
- **Key symbols/config:** `_hurd_xattr_remove`, `O_NOLINK`.
- **Dependencies/risks/study notes:** Returns `__hurd_fail(err)` directly.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/lseek.c`
- **Purpose/role:** 32-bit/word-size `lseek` wrapper over `lseek64`.
- **Key symbols/config:** overflow check `res != res64` -> `EOVERFLOW`.
- **Dependencies/risks/study notes:** Correct cross-ABI truncation handling.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/lseek64.c`
- **Purpose/role:** Core file seek RPC.
- **Key symbols/config:** `__io_seek`, `HURD_DPORT_USE`.
- **Dependencies/risks/study notes:** Central seek primitive for `lseek` aliases.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/lsetxattr.c`
- **Purpose/role:** non-follow symlink xattr set.
- **Key symbols/config:** `_hurd_xattr_set`, flags pass-through.
- **Dependencies/risks/study notes:** Minimal wrapper.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/lstat.c`
- **Purpose/role:** `lstat` (struct stat) built on `fstatat64` common path.
- **Key symbols/config:** `__fstatat64_common(..., O_NOLINK)`, `stat64_conv`.
- **Dependencies/risks/study notes:** Conversion risk on ABI width mismatch.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/lstat64.c`
- **Purpose/role:** `lstat64` using shared `fstatat64` helper.
- **Key symbols/config:** `O_NOLINK`.
- **Dependencies/risks/study notes:** Thin wrapper.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/lutimes.c`
- **Purpose/role:** Set symlink timestamps (`lutimes`).
- **Key symbols/config:** `hurd_futimes` helper from `utime-helper.c`, `O_NOLINK`.
- **Dependencies/risks/study notes:** Depends on helper semantics for timeval normalization.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/lxstat.c`
- **Purpose/role:** Legacy versioned `_lxstat` symbol compatibility.
- **Key symbols/config:** `LIB_COMPAT(... GLIBC_2_0 .. GLIBC_2_33)`, `_STAT_VER`.
- **Dependencies/risks/study notes:** ABI compatibility shim; rejects wrong version.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/lxstat64.c`
- **Purpose/role:** Legacy versioned `_lxstat64` compatibility entry.
- **Key symbols/config:** `LIB_COMPAT(... GLIBC_2_1 .. GLIBC_2_33)`, `_STAT_VER`.
- **Dependencies/risks/study notes:** Same compatibility role for 64-bit stat.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/malloc-machine.h`
- **Purpose/role:** Hurd malloc platform hook tweaks.
- **Key symbols/config:** overrides `__madvise` as no-op (Hurd stub), then includes generic malloc-machine.
- **Dependencies/risks/study notes:** Performance/fragmentation behavior may differ due to disabled madvise path.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/mig-reply.c`
- **Purpose/role:** MiG reply-port management wrappers.
- **Key symbols/config:** TLS vs non-TLS fallback (`__hurd_reply_port0`), `__mig_get_reply_port`, `__mig_dealloc_reply_port`.
- **Dependencies/risks/study notes:** Critical for all MiG stubs; wrong behavior breaks RPC reliability or leaks rights.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/min-eloop-threshold.h`
- **Purpose/role:** Defines symlink loop diagnosis policy floor.
- **Key symbols/config:** `MIN_ELOOP_THRESHOLD 32`.
- **Dependencies/risks/study notes:** Affects path resolution policy and `sysconf`-visible limits.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/mkdir.c`
- **Purpose/role:** `mkdir` wrapper to `mkdirat`.
- **Key symbols/config:** `__mkdirat(AT_FDCWD, ...)`.
- **Dependencies/risks/study notes:** Behavior centralized in `mkdirat.c`.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/mkdirat.c`
- **Purpose/role:** Directory creation relative to dirfd.
- **Key symbols/config:** special-case `"/"` -> `EEXIST`; `__directory_name_split_at`; permission masked with `~_hurd_umask`.
- **Dependencies/risks/study notes:** Relies on split helper and global umask state.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/mknodat.c`
- **Purpose/role:** Creates special files by creating node + setting translator + linking.
- **Key symbols/config:** `_HURD_CHRDEV/_BLKDEV/_FIFO`, `__dir_mkfile`, `__file_set_translator`, major/minor string encoding.
- **Dependencies/risks/study notes:** Hurd-specific device model via translators; multi-step non-atomic flow can leave partial artifacts on failure.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/mlock.c`
- **Purpose/role:** Page wire (`mlock`) for address range.
- **Key symbols/config:** `__vm_wire`, page rounding (`trunc_page`/`round_page`), privileged host fallback.
- **Dependencies/risks/study notes:** Privilege and host-port handling determine success/error behavior.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/mlockall.c`
- **Purpose/role:** Wire all process mappings.
- **Key symbols/config:** requires privileged host via `__get_privileged_ports`; `__vm_wire_all`.
- **Dependencies/risks/study notes:** Unlike `mlock`, no host-self fallback; stricter permission path.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/mmap.c`
- **Purpose/role:** Main Hurd `mmap` implementation over Mach VM and `io_map`.
- **Key symbols/config:** alignment checks, `MAP_FIXED/MAP_EXCL/MAP_32BIT`, `__io_map` object selection logic, fallback remap behavior.
- **Dependencies/risks/study notes:** High-risk memory-mapping core; non-atomic MAP_FIXED replacement noted, nuanced permission/object logic, architecture-specific behavior.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/mmap64.c`
- **Purpose/role:** 64-bit offset wrapper for `mmap`.
- **Key symbols/config:** rejects offset not representable as `vm_offset_t` (`EOVERFLOW`).
- **Dependencies/risks/study notes:** Ensures Mach VM offset-width constraints are enforced.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/mremap.c`
- **Purpose/role:** Hurd `mremap` via `vm_region/vm_map/vm_deallocate`.
- **Key symbols/config:** supports `MREMAP_MAYMOVE` and partial `MREMAP_FIXED`; explicitly rejects unsupported flag combos and overlap.
- **Dependencies/risks/study notes:** Not fully Linux-atomic (commented); relies on VM-region assumptions (single-region exactness).

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/msync.c`
- **Purpose/role:** Sync mapped objects by iterating VM regions and calling `__vm_object_sync`.
- **Key symbols/config:** flag mapping (`MS_INVALIDATE`, `MS_ASYNC`), cancellation window around sync RPC.
- **Dependencies/risks/study notes:** Handles holes/region boundaries manually; behavior depends on object-backed mappings.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/munlock.c`
- **Purpose/role:** Unwire pages in range.
- **Key symbols/config:** `__vm_wire(..., VM_PROT_NONE)`.
- **Dependencies/risks/study notes:** Mirrors `mlock` mechanics.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/munlockall.c`
- **Purpose/role:** Unwire all process pages.
- **Key symbols/config:** `__vm_wire_all(..., VM_WIRE_NONE)`.
- **Dependencies/risks/study notes:** Requires privileged host handle.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/not-cancel.h`
- **Purpose/role:** Declares Hurd non-cancelable libc syscall variants/macros.
- **Key symbols/config:** `__*_nocancel` prototypes, alias macros (`open64`, `fcntl64`), inline `__getrandom_nocancel_nostatus_direct`.
- **Dependencies/risks/study notes:** Central to cancellation semantics in wrappers (`read/open/pread/pwrite/...`); mismatch causes cancellation-point regressions.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/open.c`
- **Purpose/role:** Cancelable `open`/`open64` implementation using Hurd name lookup and fd interning.
- **Key symbols/config:** `__OPEN_NEEDS_MODE`, `LIBC_CANCEL_ASYNC`, `__file_name_lookup`, `_hurd_intern_fd`.
- **Dependencies/risks/study notes:** Core path-open entry; correctness tied to fd table interning and cancellation boundaries.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/open64.c`
- **Purpose/role:** Placeholder noting alias is in `open.c`.
- **Key symbols/config:** none.
- **Dependencies/risks/study notes:** Build/organization artifact.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/open_nocancel.c`
- **Purpose/role:** Non-cancelable `open` variant.
- **Key symbols/config:** same lookup/interner path as `open.c`, no cancellation toggles.
- **Dependencies/risks/study notes:** Used by non-cancel contexts (incl. rtld paths).

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/openat.c`
- **Purpose/role:** Cancelable `openat`/`openat64`.
- **Key symbols/config:** `__file_name_lookup_at`, cancellation wrappers.
- **Dependencies/risks/study notes:** Directory-fd relative resolution path; mirrors `open` behavior.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/openat64.c`
- **Purpose/role:** Placeholder noting alias is in `openat.c`.
- **Key symbols/config:** none.
- **Dependencies/risks/study notes:** Organization artifact.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/openat_nocancel.c`
- **Purpose/role:** Non-cancelable `openat`.
- **Key symbols/config:** `__file_name_lookup_at` + `_hurd_intern_fd`.
- **Dependencies/risks/study notes:** Used where cancellation must be suppressed.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/opendir.c`
- **Purpose/role:** DIR stream creation from path/fd with Hurd fd internals.
- **Key symbols/config:** `_hurd_fd_opendir`, `__opendirat`, `O_DIRECTORY|O_CLOEXEC|O_NONBLOCK`, `dirstream.h`.
- **Dependencies/risks/study notes:** Mixes fd-level and DIR-level ownership; rtld path uses nocancel open. `__opendir` currently has a TODO path split.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/pathconf.c`
- **Purpose/role:** `pathconf` via file RPC.
- **Key symbols/config:** `__io_pathconf` returns int then widened to long.
- **Dependencies/risks/study notes:** Simple wrapper; beware RPC-specific supported names.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/pipe.c`
- **Purpose/role:** `pipe` thin wrapper to `pipe2`.
- **Key symbols/config:** `__pipe2(fds,0)`.
- **Dependencies/risks/study notes:** No direct logic here.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/pipe2.c`
- **Purpose/role:** Implements pipe via `socketpair` over local domain.
- **Key symbols/config:** allowed flags `O_CLOEXEC|O_NONBLOCK`; `o_to_sock_flags`; preferred protocol `S_IFIFO`; compatibility fallback for old pflocal (`EPROTONOSUPPORT`).
- **Dependencies/risks/study notes:** Hurd pipe semantics are actually bidirectional socketpair; compatibility branch is legacy-sensitive.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/poll.c`
- **Purpose/role:** `poll` built on `_hurd_select`.
- **Key symbols/config:** timeout ms -> `timespec`.
- **Dependencies/risks/study notes:** Shares readiness engine with `select/ppoll/pselect`.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/ppoll.c`
- **Purpose/role:** `ppoll` variant with `timespec` and optional sigmask.
- **Key symbols/config:** direct `_hurd_select(..., timeout, sigmask)`.
- **Dependencies/risks/study notes:** Minimal wrapper.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/pread.c`
- **Purpose/role:** `pread` wrapper to 64-bit version.
- **Key symbols/config:** casts `off_t` to `off64_t`.
- **Dependencies/risks/study notes:** Alias-level glue.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/pread64.c`
- **Purpose/role:** Cancelable `pread64` wrapper around nocancel primitive.
- **Key symbols/config:** `LIBC_CANCEL_ASYNC`, `__pread64_nocancel`.
- **Dependencies/risks/study notes:** Defines cancellation-point behavior.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/pread64_nocancel.c`
- **Purpose/role:** Core positional read implementation.
- **Key symbols/config:** rejects negative offset; `_hurd_fd_read(descriptor,...,offset)`.
- **Dependencies/risks/study notes:** Returns `__hurd_dfail` on RPC/FD errors.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/prof-freq.c`
- **Purpose/role:** Placeholder preventing generic `prof-freq.c` from being used.
- **Key symbols/config:** comment-only, real implementation in `profil.c`.
- **Dependencies/risks/study notes:** Build-selection control file.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/profil.c`
- **Purpose/role:** Statistical profiling (`profil`) via Mach PC sampling and collector thread.
- **Key symbols/config:** `__task_enable_pc_sampling`, collector thread + timeout loop, fork hooks, custom MiG stub inclusion with overridden reply-port behavior.
- **Dependencies/risks/study notes:** Highly specialized/concurrency-sensitive; explicit “no TLS dependency” constraints in sampling path.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/pselect.c`
- **Purpose/role:** `pselect` wrapper onto `_hurd_select`.
- **Key symbols/config:** passes fd_sets + timespec + sigmask.
- **Dependencies/risks/study notes:** Unified readiness backend.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/ptrace.c`
- **Purpose/role:** Hurd ptrace operations implemented via proc/task/msg RPCs.
- **Key symbols/config:** handles attach/detach/cont/peek/poke/register access; thread selection via `__task_threads`.
- **Dependencies/risks/study notes:** Large, architecture/task-model-dependent surface; several operations marked unsupported or assume first thread is user thread.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/ptsname.c`
- **Purpose/role:** pty slave-name retrieval (`ptsname`, `ptsname_r`, internal helper).
- **Key symbols/config:** `__term_get_bottom_type` check for master/slave side, `__term_get_peername`, optional stat fill.
- **Dependencies/risks/study notes:** Uses static storage in `ptsname` (non-thread-safe by design), ENOTTY mapping from RPC capability failures.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/pwrite.c`
- **Purpose/role:** `pwrite` wrapper to 64-bit variant.
- **Key symbols/config:** forwards offset cast.
- **Dependencies/risks/study notes:** alias glue.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/pwrite64.c`
- **Purpose/role:** Cancelable `pwrite64` wrapper around nocancel path.
- **Key symbols/config:** `LIBC_CANCEL_ASYNC`, `__pwrite64_nocancel`.
- **Dependencies/risks/study notes:** cancellation-point wrapper.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/pwrite64_nocancel.c`
- **Purpose/role:** Core positional write implementation.
- **Key symbols/config:** negative offset check; `_hurd_fd_write(...,offset)`.
- **Dependencies/risks/study notes:** direct Hurd fd backend call.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/read.c`
- **Purpose/role:** Cancelable `read`.
- **Key symbols/config:** wrapper around `__read_nocancel` with async cancellation scope.
- **Dependencies/risks/study notes:** central libc cancellation semantics for reads.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/read_nocancel.c`
- **Purpose/role:** Non-cancelable read primitive.
- **Key symbols/config:** `_hurd_fd_read(...,-1)` for current file offset.
- **Dependencies/risks/study notes:** shared low-level primitive for many call paths.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/readdir.c`
- **Purpose/role:** `readdir` compatibility wrapper over `readdir64`.
- **Key symbols/config:** compile-time layout assertions, ino down-conversion with `EOVERFLOW`.
- **Dependencies/risks/study notes:** ABI conversion correctness file.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/readdir64.c`
- **Purpose/role:** Main DIR iteration implementation with buffer refill via `__dir_readdir`.
- **Key symbols/config:** `DIR` internals (`__ptr/__data/__entry_ptr`), out-of-line buffer replacement and VM deallocation, skip deleted entries.
- **Dependencies/risks/study notes:** Stream-state integrity and VM buffer ownership are key risk areas.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/readdir64_r.c`
- **Purpose/role:** Reentrant directory read API (`readdir64_r`).
- **Key symbols/config:** same refill loop as `readdir64`, copies entry into caller buffer.
- **Dependencies/risks/study notes:** Deprecated POSIX API but still supported; maintain parity with non-`_r` logic.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/readdir_r.c`
- **Purpose/role:** `readdir_r` compatibility wrapper/converter.
- **Key symbols/config:** uses `__readdir64_r`; structure field conversion.
- **Dependencies/risks/study notes:** Legacy API bridge; conversion risk mostly in layout/size assumptions.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/readlink.c`
- **Purpose/role:** `readlink` wrapper to `readlinkat`.
- **Key symbols/config:** `AT_FDCWD`.
- **Dependencies/risks/study notes:** logic centralized in `readlinkat.c`.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/readlinkat.c`
- **Purpose/role:** Reads symlink contents via explicit lookup/stat/dir_lookup/io_read flow.
- **Key symbols/config:** `O_NOLINK` lookup for the link itself, `__io_stat` type check `S_ISLNK`, retry contract checks (`FS_RETRY_NORMAL`), out-of-line read buffer handling.
- **Dependencies/risks/study notes:** More defensive than a direct RPC; failure path correctness and strict retry expectations are important.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/reboot.c`
- **Purpose/role:** Reboot via startup server using privileged host port.
- **Key symbols/config:** `__get_privileged_ports`, `_SERVERS_STARTUP`, `__startup_reboot`.
- **Dependencies/risks/study notes:** Permission-gated administrative call.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/recv.c`
- **Purpose/role:** `recv` socket data receive.
- **Key symbols/config:** `__socket_recv`, cancellation scope, ENOTSOCK mapping for `MIG_BAD_ID/EOPNOTSUPP`.
- **Dependencies/risks/study notes:** Handles out-of-line payload/control buffers; correctly deallocates.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/recvfrom.c`
- **Purpose/role:** `recvfrom` with optional source address extraction.
- **Key symbols/config:** `__socket_recv` + `__socket_whatis_address`, address length truncation.
- **Dependencies/risks/study notes:** Source address RPC can fail independently; careful errno mapping needed.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/recvmsg.c`
- **Purpose/role:** Full `recvmsg` with iovec scatter, ancillary data, and SCM_RIGHTS fd import.
- **Key symbols/config:** reauthentication helper (`__io_reauthenticate` + `__auth_user_authenticate`), control parsing via `CMSG_*`, `_hurd_intern_fd`.
- **Dependencies/risks/study notes:** Complex ownership/error-cleanup path; high regression risk in partial SCM_RIGHTS failures and cleanup loop.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/removexattr.c`
- **Purpose/role:** remove xattr by path.
- **Key symbols/config:** `_hurd_xattr_remove`.
- **Dependencies/risks/study notes:** basic wrapper.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/rename.c`
- **Purpose/role:** `rename` wrapper to `renameat2`.
- **Key symbols/config:** passes zero flags.
- **Dependencies/risks/study notes:** central behavior in `renameat2.c`.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/renameat.c`
- **Purpose/role:** `renameat` wrapper to `renameat2`.
- **Key symbols/config:** zero flags path.
- **Dependencies/risks/study notes:** keeps flag handling unified.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/renameat2.c`
- **Purpose/role:** Relative rename with limited Linux-flag support.
- **Key symbols/config:** rejects unsupported `RENAME_EXCHANGE/WHITEOUT`; supports `RENAME_NOREPLACE` via `excl`.
- **Dependencies/risks/study notes:** Uses `__directory_name_split_at` + `__dir_rename`; feature gaps intentionally return `ENOSYS`.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/res_enable_icmp.c`
- **Purpose/role:** Resolver hook is a no-op on Hurd.
- **Key symbols/config:** `__res_enable_icmp` returns 0.
- **Dependencies/risks/study notes:** Documents absence of Linux `IP_RECVERR` equivalent.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/revoke.c`
- **Purpose/role:** `revoke` implementation via `__io_revoke`.
- **Key symbols/config:** path lookup then revoke RPC.
- **Dependencies/risks/study notes:** administrative file-descriptor invalidation primitive.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/rewinddir.c`
- **Purpose/role:** `rewinddir` implemented via `seekdir(0)`.
- **Key symbols/config:** delegates to `__seekdir`.
- **Dependencies/risks/study notes:** trivial wrapper.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/rmdir.c`
- **Purpose/role:** Remove directory entry via parent split + `__dir_rmdir`.
- **Key symbols/config:** `__directory_name_split`.
- **Dependencies/risks/study notes:** straightforward path operation wrapper.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/sbrk.c`
- **Purpose/role:** `sbrk` over Hurd brk state.
- **Key symbols/config:** `_hurd_brk_lock`, `_hurd_set_brk`, critical section macros.
- **Dependencies/risks/study notes:** Legacy heap-growth API; lock correctness critical in multi-thread context.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/sched_gets.c`
- **Purpose/role:** `sched_getscheduler` stub behavior.
- **Key symbols/config:** always returns `SCHED_OTHER`.
- **Dependencies/risks/study notes:** Indicates limited scheduler policy model exposure.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/sched_sets.c`
- **Purpose/role:** `sched_setscheduler` limited policy support.
- **Key symbols/config:** accepts only `SCHED_OTHER` with priority 0; `SCHED_FIFO/RR` => `ENOTSUP`.
- **Dependencies/risks/study notes:** API surface intentionally constrained.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/seekdir.c`
- **Purpose/role:** Repositions DIR stream by logical entry index.
- **Key symbols/config:** sets `dirp->__entry_ptr = pos` and invalidates buffer (`__size = 0`).
- **Dependencies/risks/study notes:** relies on subsequent `readdir` refill semantics.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/select.c`
- **Purpose/role:** `select` wrapper over `_hurd_select`.
- **Key symbols/config:** timeval -> timespec conversion.
- **Dependencies/risks/study notes:** shared readiness backend with poll-family calls.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/send.c`
- **Purpose/role:** `send` socket wrapper.
- **Key symbols/config:** `__socket_send`, cancellation scope, ENOTSOCK mapping.
- **Dependencies/risks/study notes:** standard data-only send path.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/sendfile.c`
- **Purpose/role:** `sendfile` width adapter to `sendfile64`.
- **Key symbols/config:** off_t/off64_t bridging.
- **Dependencies/risks/study notes:** keeps 32-bit offset ABI compatibility.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/sendfile64.c`
- **Purpose/role:** Basic sendfile via `io_read` then `io_write`.
- **Key symbols/config:** out-of-line read buffer, `__munmap` cleanup, optional offset update.
- **Dependencies/risks/study notes:** Not zero-copy end-to-end in all cases; address-space pressure risk for large counts.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/sendmsg.c`
- **Purpose/role:** Full `sendmsg` with iovec gathering, destination address-port creation, SCM_RIGHTS export.
- **Key symbols/config:** local-domain path uses `__ifsock_getsockaddr`; control parsing with `CMSG_*`; `__io_restrict_auth` for fd passing.
- **Dependencies/risks/study notes:** Complex ancillary-data path; failure cleanup and mixed AF_LOCAL/non-local handling are sensitive areas.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/sendto.c`
- **Purpose/role:** `sendto` implementation with optional destination conversion to address port.
- **Key symbols/config:** AF_LOCAL path -> file lookup + ifsock RPC; otherwise `__socket_create_address`.
- **Dependencies/risks/study notes:** Correct destination-port lifetime and error mapping are key.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/setdomain.c`
- **Purpose/role:** Implements `setdomainname` by writing `/etc/nisdomain`.
- **Key symbols/config:** `_hurd_set_host_config`.
- **Dependencies/risks/study notes:** Hurd models host config as files, not kernel sysctl-like state.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/setegid.c`
- **Purpose/role:** Sets effective gid by rebuilding auth handle.
- **Key symbols/config:** `_hurd_id` mutation + `__auth_makeauth` + `__setauth`, EINTR retry.
- **Dependencies/risks/study notes:** Identity changes are auth-port transactions; cache invalidation correctness is important.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/seteuid.c`
- **Purpose/role:** Sets effective uid via new auth handle.
- **Key symbols/config:** same pattern as `setegid`.
- **Dependencies/risks/study notes:** Shares critical auth/ID-cache semantics.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/setgid.c`
- **Purpose/role:** Sets gid; root path also updates real/saved gids.
- **Key symbols/config:** conditional root check via effective uid==0, builds new gen/aux gid sets.
- **Dependencies/risks/study notes:** Permission semantics encoded by auth composition rather than kernel syscall.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/setgroups.c`
- **Purpose/role:** Replaces group list for current process via auth regeneration.
- **Key symbols/config:** pre-faults `groups[]` before lock, `__auth_makeauth`, `__setauth`.
- **Dependencies/risks/study notes:** Stack VLA usage (`gid_t new[n]`) and lock+RPC retry pattern.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/sethostid.c`
- **Purpose/role:** Sets hostid by writing `/etc/hostid` as 8 hex chars.
- **Key symbols/config:** `_itoa_word`, `_hurd_set_host_config`.
- **Dependencies/risks/study notes:** File-backed host configuration pattern.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/sethostname.c`
- **Purpose/role:** Sets hostname by writing `/etc/hostname`.
- **Key symbols/config:** `_hurd_set_host_config`.
- **Dependencies/risks/study notes:** Same file-backed config model.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/setitimer.c`
- **Purpose/role:** Implements `setitimer` (mainly `ITIMER_REAL`) using dedicated timer thread and signal preemptor.
- **Key symbols/config:** global timer state (`_hurd_itimerval`, `_hurd_itimer_thread`), `timer_thread`, `restart_itimer`, lock interplay `_hurd_siglock` + `_hurd_itimer_lock`, fork child hook.
- **Dependencies/risks/study notes:** Very concurrency-sensitive and explicitly “temporary” style; race/timing bugs here directly affect SIGALRM behavior.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/setlogin.c`
- **Purpose/role:** Sets login name via proc server.
- **Key symbols/config:** `__proc_setlogin`.
- **Dependencies/risks/study notes:** Simple proc RPC wrapper.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/setpgid.c`
- **Purpose/role:** Sets process group and synchronizes with signal thread state update.
- **Key symbols/config:** `__proc_setpgrp`, `_hurd_pids_changed_stamp`, `lll_wait`.
- **Dependencies/risks/study notes:** Explicit post-RPC synchronization avoids returning before internal PID state refresh.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/setpriority.c`
- **Purpose/role:** Implements `setpriority` across process sets.
- **Key symbols/config:** `_hurd_priority_which_map`, `__proc_pid2task`, task priority policy calls, result aggregation (`nperm/nacces/nwin`).
- **Dependencies/risks/study notes:** Complex partial-success semantics; maps Mach/task errors to POSIX outcomes.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/setregid.c`
- **Purpose/role:** Sets real/effective gid pair (`-1` means unchanged) by auth rebuild.
- **Key symbols/config:** updates gen/aux gid vectors as needed; `__auth_makeauth` + `__setauth`.
- **Dependencies/risks/study notes:** Same identity-cache and retry discipline as other set*id calls.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/setresgid.c`
- **Purpose/role:** Sets real/effective/saved gids.
- **Key symbols/config:** constructs replacement aux vector when saved gid missing; updates `_hurd_id` vectors conditionally.
- **Dependencies/risks/study notes:** Edge cases when existing gid lists are short are handled manually; correctness depends on vector construction logic.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/setresuid.c`
- **Purpose/role:** Sets real/effective/saved uids via auth reconstruction.
- **Key symbols/config:** analogous to `setresgid` with uid vectors.
- **Dependencies/risks/study notes:** Same subtle list-length/`-1` semantics; central for credential transitions.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/setreuid.c`
- **Purpose/role:** Sets real/effective uid pair (`-1` unchanged).
- **Key symbols/config:** conditional updates to `_hurd_id.gen/aux.uids`, `__auth_makeauth`, `__setauth`.
- **Dependencies/risks/study notes:** Standard Hurd credentials update pattern with critical-section EINTR retries.

