# Research: sources/base-system/glibc/sysdeps/mach/hurd/close_nocancel_nostatus.c

Source group: `group-002788-69955a62d7f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/mach/hurd/Implies`
- Purpose & integration: Declares sysdeps resolution order for GNU/Hurd builds; pulls in shared GNU code plus BSD- and HTL-related layers.
- Important symbols/config: `gnu`, `unix/bsd`, `mach/hurd/htl`.
- Dependencies: glibc sysdeps selection mechanism.
- Risks & study notes: Ordering affects which implementations win; mis-order can silently change ABI/behavior.

## `sources/base-system/glibc/sysdeps/mach/hurd/Makeconfig`
- Purpose & integration: Hurd-specific top-level build config overrides.
- Important symbols/config: `static-start-installed-name = crt0.o`, `libc-reentrant = yes`, `sysdep-ld-library-path = .../mach:.../hurd`.
- Dependencies: glibc Makerules/Makeconfig variable consumption.
- Risks & study notes: Startup object naming and search-path values directly affect static-link/runtime linker behavior.

## `sources/base-system/glibc/sysdeps/mach/hurd/Makefile`
- Purpose & integration: Core Hurd build orchestration for generated headers, linker behavior, sysdep routine lists, and expected test failures/unsupported cases.
- Important symbols/config: header generation (`errnos.d`, `stamp-errnos`), `inhibit-sysdep-asm`, `inhibit-unix-syscalls`, Hurd/Mach RPC libs double-link strategy (`libmachuser-link.so`, `libhurduser-link.so`), static start objects (`crt0.o`), many `test-xfail-*`/`tests-unsupported`.
- Dependencies: Mach/Hurd generated headers, manual `errno.texi`, awk script, shared-object linking pipeline, subdir-specific glibc build hooks.
- Risks & study notes: Very high coupling; link-order/circular-dependency logic is fragile. XFAIL inventory encodes known platform gaps and should be reviewed when updating kernel/servers.

## `sources/base-system/glibc/sysdeps/mach/hurd/Subdirs`
- Purpose & integration: Forces `hurd` subdir early build order (after `mach` preference implied by comments) for generated-header availability.
- Important symbols/config: `first hurd`.
- Dependencies: glibc subdir traversal logic.
- Risks & study notes: Build performance/reliability tradeoff; wrong order can trigger repeated fallback makes.

## `sources/base-system/glibc/sysdeps/mach/hurd/Versions`
- Purpose & integration: Symbol version map for Hurd `libc` and `ld`.
- Important symbols/config: versioned exports (`GLIBC_2.0`, `2.2.6`, `2.32`, `2.35`, `GLIBC_PRIVATE`) and cross-shared weak/shared functions.
- Dependencies: linker version scripts, ABI lists, rtld/libc split internals.
- Risks & study notes: ABI-critical; mismatches break compatibility or override behavior between ld.so and libc.

## `sources/base-system/glibc/sysdeps/mach/hurd/_Fork.c`
- Purpose & integration: Full Hurd implementation of `_Fork` cloning task/thread/port state and registering child with proc server.
- Important symbols/config: hook sets (`_hurd_fork_prepare/setup/child/parent_hook`), lock set (`_hurd_fork_locks`), heavy Mach RPC flow (`task_create`, port copying, thread state setup, `_hurd_tls_fork`, `proc_child`).
- Dependencies: Hurd sigstate/threadvar, Mach task/port/thread APIs, malloc fork hooks, unwind/TLS helpers.
- Risks & study notes: Extremely concurrency-sensitive; lock ordering, EINTR retry path, and error cleanup are complex. Any change requires deep fork/thread/port invariant testing.

## `sources/base-system/glibc/sysdeps/mach/hurd/_exit.c`
- Purpose & integration: Hard process termination path for Hurd; reports status to proc server then terminates task.
- Important symbols/config: `_hurd_exit`, `_exit`, weak alias `_Exit`, fallback infinite crash loop.
- Dependencies: proc RPC `__proc_mark_exit`, Mach `__task_terminate`.
- Risks & study notes: Designed never to return; last-resort loop reflects failure handling in pathological states.

## `sources/base-system/glibc/sysdeps/mach/hurd/accept.c`
- Purpose & integration: POSIX `accept` wrapper via `__libc_accept4(...,0)`.
- Important symbols/config: `accept` delegating flags=0.
- Dependencies: `accept4` implementation.
- Risks & study notes: Behavior inherited from `accept4`; no standalone socket logic here.

## `sources/base-system/glibc/sysdeps/mach/hurd/accept4.c`
- Purpose & integration: Hurd socket accept with optional `O_CLOEXEC`/`O_NONBLOCK`.
- Important symbols/config: `sock_to_o_flags`, cancellation wrappers, address retrieval via `__socket_whatis_address`, fd intern via `_hurd_intern_fd`.
- Dependencies: Hurd FD/socket abstractions, Mach port deallocation/VM buffer management.
- Risks & study notes: Correct handling of out-of-line address buffers and error remapping (`EOPNOTSUPP` path) is key.

## `sources/base-system/glibc/sysdeps/mach/hurd/access.c`
- Purpose & integration: `access` implemented through `faccessat`.
- Important symbols/config: `__access` -> `__faccessat(AT_FDCWD, ...,0)`.
- Dependencies: `faccessat` codepath.
- Risks & study notes: Semantics driven entirely by `faccessat`.

## `sources/base-system/glibc/sysdeps/mach/hurd/adjtime.c`
- Purpose & integration: `adjtime` via host privileged Mach port.
- Important symbols/config: validates `tv_usec` range; optional delta-omit behavior under `MACH_ADJTIME_USECS_OMIT`.
- Dependencies: `__get_privileged_ports`, `__host_adjust_time`.
- Risks & study notes: Privilege requirement maps failures to `EPERM`; subtle behavior when `delta==NULL` depends on compile-time macro.

## `sources/base-system/glibc/sysdeps/mach/hurd/arch-fd_to_filename.h`
- Purpose & integration: Hurd path prefix for FD-to-name helpers.
- Important symbols/config: `FD_TO_FILENAME_PREFIX "/dev/fd/"`.
- Dependencies: users of generic fd-to-filename logic.
- Risks & study notes: Assumes `/dev/fd` semantics provided by translators.

## `sources/base-system/glibc/sysdeps/mach/hurd/bind.c`
- Purpose & integration: Socket bind with special AF_LOCAL translator workflow.
- Important symbols/config: AF_LOCAL path uses `dir_mkfile` + `file_set_translator(_HURD_IFSOCK)` + `ifsock_getsockaddr` + `dir_link`; fallback address creation via `__socket_create_address`.
- Dependencies: Hurd filesystem translator RPCs, socket RPCs, sun_path helper.
- Risks & study notes: Complex local-socket race/error mapping (`EEXIST`→`EADDRINUSE`, `MIG_BAD_ID` handling); requires careful port cleanup.

## `sources/base-system/glibc/sysdeps/mach/hurd/brk.c`
- Purpose & integration: Program break/data-segment management on Hurd VM.
- Important symbols/config: `_hurd_brk`, `_hurd_data_end`, `_hurd_brk_lock`, `DATA_SIZE`, `_hurd_set_brk`, init hook `SET_RELHOOK(_hurd_preinit_hook, init_brk)`.
- Dependencies: Mach VM (`vm_map`, `vm_protect`, `vm_allocate`), rlimit lock/state.
- Risks & study notes: Non-atomic shrink/remap comments acknowledged; interaction with RLIMIT_DATA and preinit state is subtle.

## `sources/base-system/glibc/sysdeps/mach/hurd/chdir.c`
- Purpose & integration: `chdir` by replacing CWD init port.
- Important symbols/config: `_hurd_change_directory_port_from_name(&INIT_PORT_CWDIR, ...)`.
- Dependencies: Hurd port table helpers.
- Risks & study notes: Port-based cwd semantics, not Linux syscall model.

## `sources/base-system/glibc/sysdeps/mach/hurd/check_fds.c`
- Purpose & integration: Security hardening for setuid/setgid programs ensuring fds 0/1/2 are valid.
- Important symbols/config: hook `SET_RELHOOK(_hurd_fd_subinit, init_standard_fds)`, opens `/dev/null` for missing std fds.
- Dependencies: Hurd fd table allocation, secure mode flag `__libc_enable_secure`.
- Risks & study notes: On unrecoverable failure intentionally aborts forever; static build linker-include stub provided.

## `sources/base-system/glibc/sysdeps/mach/hurd/check_native.c`
- Purpose & integration: Reuses generic inet implementation.
- Important symbols/config: `#include <inet/check_native.c>`.
- Dependencies: inet subsystem source.
- Risks & study notes: Hurd-specific behavior only if generic code uses Hurd-defined macros/types.

## `sources/base-system/glibc/sysdeps/mach/hurd/check_pf.c`
- Purpose & integration: Reuses generic inet protocol-family check code.
- Important symbols/config: `#include <inet/check_pf.c>`.
- Dependencies: inet subsystem.
- Risks & study notes: Thin redirect file.

## `sources/base-system/glibc/sysdeps/mach/hurd/chflags.c`
- Purpose & integration: BSD-style file flags change by path.
- Important symbols/config: direct lookup + `__file_chflags`.
- Dependencies: Hurd file RPC.
- Risks & study notes: Not namespaced as `__chflags` (comment notes API oddity).

## `sources/base-system/glibc/sysdeps/mach/hurd/chmod.c`
- Purpose & integration: `chmod` implemented via `fchmodat`.
- Important symbols/config: `__chmod -> __fchmodat(AT_FDCWD,...,0)`.
- Dependencies: `fchmodat`.
- Risks & study notes: Centralizes semantics in at-variant path.

## `sources/base-system/glibc/sysdeps/mach/hurd/chown.c`
- Purpose & integration: `chown` via `fchownat`.
- Important symbols/config: `__chown -> __fchownat(AT_FDCWD,...,0)`.
- Dependencies: at-variant implementation.
- Risks & study notes: Same caveat as chmod wrapper.

## `sources/base-system/glibc/sysdeps/mach/hurd/chroot.c`
- Purpose & integration: Hurd `chroot` by setting process root port.
- Important symbols/config: appends `/.` for directory check; `__file_reparent` then `_hurd_port_set(INIT_PORT_CRDIR, root)`.
- Dependencies: Hurd path lookup and port table.
- Risks & study notes: Explicitly notes non-root restriction difference vs traditional Unix.

## `sources/base-system/glibc/sysdeps/mach/hurd/clock.c`
- Purpose & integration: `clock()` from Mach task/user+system times.
- Important symbols/config: queries `TASK_BASIC_INFO` and `TASK_THREAD_TIMES_INFO`; sums microseconds.
- Dependencies: Mach `task_info`.
- Risks & study notes: Unit is microseconds as `clock_t` here; overflow characteristics depend on `clock_t` width.

## `sources/base-system/glibc/sysdeps/mach/hurd/clock_settime.c`
- Purpose & integration: `clock_settime` for `CLOCK_REALTIME` via host privileged RPC.
- Important symbols/config: validates nanoseconds, versioned symbols (`GLIBC_2_17`, compat `GLIBC_2_2`).
- Dependencies: privileged host port, `__host_set_time`, shlib compat macros.
- Risks & study notes: ABI-version choreography is important for old librt-era binaries.

## `sources/base-system/glibc/sysdeps/mach/hurd/close.c`
- Purpose & integration: cancellable `close`.
- Important symbols/config: async cancel section + `HURD_FD_USE(_hurd_fd_close)`, aliases `__libc_close`, `close`.
- Dependencies: Hurd fd layer, cancellation macros.
- Risks & study notes: cancellation boundary placement matters for POSIX thread semantics.

## `sources/base-system/glibc/sysdeps/mach/hurd/close_nocancel.c`
- Purpose & integration: non-cancellable close variant for internal use.
- Important symbols/config: `__close_nocancel`.
- Dependencies: Hurd fd close helper.
- Risks & study notes: Used where cancellation is unsafe (e.g., cleanup paths/rtld).

## `sources/base-system/glibc/sysdeps/mach/hurd/close_nocancel_nostatus.c`
- Purpose & integration: fire-and-forget non-cancellable close.
- Important symbols/config: `void __close_nocancel_nostatus(int fd)`.
- Dependencies: Hurd fd table.
- Risks & study notes: Intentionally drops error reporting.

## `sources/base-system/glibc/sysdeps/mach/hurd/close_range.c`
- Purpose & integration: Implements `close_range`/`CLOSE_RANGE_CLOEXEC` over Hurd dtable.
- Important symbols/config: validates bounds/flags; iterates `_hurd_dtable` under `_hurd_dtable_lock`, either sets `FD_CLOEXEC` or clears ports.
- Dependencies: Hurd fd/port structures and critical sections.
- Risks & study notes: O(n) scan, no `UNSHARE` support; correctness depends on lock discipline and fd lifecycle semantics.

## `sources/base-system/glibc/sysdeps/mach/hurd/closedir.c`
- Purpose & integration: `closedir` for Hurd dirstream/fd objects.
- Important symbols/config: deallocates mapped dir buffer, closes underlying hurd fd pointer, lock finalization.
- Dependencies: VM deallocation, `_hurd_fd_close`, dirstream layout.
- Risks & study notes: Error path unlocks lock to allow retry; unusual but intentional.

## `sources/base-system/glibc/sysdeps/mach/hurd/configure`
- Purpose & integration: Generated autoconf script for Hurd sysdeps checks.
- Important symbols/config: defines `NO_RTLD_HIDDEN`, validates `HURD_INTERFACE_VERSION >= 20020609`, probes `proc_getchildren_rusage`, sets `abort_in_ld=yes`.
- Dependencies: build host headers/tools (`egrep` etc).
- Risks & study notes: Generated file; edit `configure.ac` instead.

## `sources/base-system/glibc/sysdeps/mach/hurd/configure.ac`
- Purpose & integration: Source autoconf logic for Hurd-specific configure checks.
- Important symbols/config: `AC_DEFINE(NO_RTLD_HIDDEN)`, macro `hurd_RPC_CHECK`, `HAVE_HURD_PROC_GETCHILDREN_RUSAGE`, `abort_in_ld=yes`.
- Dependencies: Hurd headers availability and interface defs.
- Risks & study notes: Governs conditional codepaths (`getrusage` child support, rtld hidden-policy constraints).

## `sources/base-system/glibc/sysdeps/mach/hurd/connect.c`
- Purpose & integration: Socket connect implementation, with AF_LOCAL file/translator path handling.
- Important symbols/config: local-domain path lookup + `__ifsock_getsockaddr`; RPC connect under cancellation.
- Dependencies: Hurd fd/socket APIs, ifsock translator protocol.
- Risks & study notes: Proper conversion of translator errors (`ENOTSOCK`) and cancellation windows is key.

## `sources/base-system/glibc/sysdeps/mach/hurd/device-nrs.h`
- Purpose & integration: Device classification helper for tty detection.
- Important symbols/config: `DEV_TTY_P(statp) ((statp)->st_fstype == FSTYPE_TERM)`.
- Dependencies: Hurd stat filesystem-type field.
- Risks & study notes: Hurd-specific tty determination differs from major/minor number heuristics.

## `sources/base-system/glibc/sysdeps/mach/hurd/dirfd.c`
- Purpose & integration: Derives integer fd from `DIR*` by scanning Hurd dtable for matching `struct hurd_fd*`.
- Important symbols/config: lock `_hurd_dtable_lock`; returns `EINVAL` if not found.
- Dependencies: dirstream stores raw hurd fd pointer.
- Risks & study notes: O(n) lookup; relies on stable pointer identity.

## `sources/base-system/glibc/sysdeps/mach/hurd/dirstream.h`
- Purpose & integration: Hurd `DIR` internals definition.
- Important symbols/config: `struct __dirstream` fields (`__fd` pointer, buffer pointers, entry counters, allocation, lock).
- Dependencies: Hurd directory format matches `struct dirent`.
- Risks & study notes: ABI-internal; fields tightly coupled with `readdir`/`seekdir` code.

## `sources/base-system/glibc/sysdeps/mach/hurd/dl-execstack.c`
- Purpose & integration: rtld support to make stack executable when needed.
- Important symbols/config: `_dl_make_stack_executable`, validates `stack_endp == __libc_stack_end`, uses `_dl_hurd_data->stack_base/size`, updates `GL(dl_stack_prot_flags)`.
- Dependencies: rtld state, startup data, `mprotect`.
- Risks & study notes: Static-link path returns `ENOSYS`; strict pointer check can fail callers passing different stack marker.

## `sources/base-system/glibc/sysdeps/mach/hurd/dl-execve.h`
- Purpose & integration: Declaration for rtld-private exec helper.
- Important symbols/config: `__rtld_execve`.
- Dependencies: definition in `dl-sysdep.c`.
- Risks & study notes: Header-only linkage glue.

## `sources/base-system/glibc/sysdeps/mach/hurd/dl-fcntl.h`
- Purpose & integration: Declares which fcntl-related functions stay hidden in ld.so.
- Important symbols/config: only `__fcntl` hidden; comment explains `__open` cannot be hidden.
- Dependencies: rtld symbol-preemption model.
- Risks & study notes: Incorrect hidden-ness breaks bootstrap-to-libc override behavior.

## `sources/base-system/glibc/sysdeps/mach/hurd/dl-mman.h`
- Purpose & integration: ld.so hidden declarations for mman helpers.
- Important symbols/config: `__mprotect`, `__munmap` hidden; `__mmap` intentionally not hidden.
- Dependencies: rtld/libc preemption.
- Risks & study notes: Same hidden visibility contract as fcntl/unistd headers.

## `sources/base-system/glibc/sysdeps/mach/hurd/dl-sysdep.c`
- Purpose & integration: Major Hurd rtld OS glue: startup parsing, bootstrap RPC setup, minimal weak syscalls, rtld `execve`, and fallback runtime helpers.
- Important symbols/config: `_dl_sysdep_start`, `_dl_hurd_data`, weak overridable `__open/__close/__read/__write/__mmap/...`, `__rtld_execve`, `_hurd_intr_rpc_mach_msg`, `_dl_show_auxv` no-op.
- Dependencies: Hurd startup protocol, Mach ports/VM, dynamic linker internals, tunables, symbol-version contract with `Versions`.
- Risks & study notes: High-risk bootstrap code; hidden/preemptible symbol choices are ABI-critical. Many weak stubs intentionally minimal and not full libc behavior.

## `sources/base-system/glibc/sysdeps/mach/hurd/dl-sysdep.h`
- Purpose & integration: Hurd rtld sysdep defines.
- Important symbols/config: `RTLD_PRIVATE_ERRNO 0`, declaration `_dl_init_first`.
- Dependencies: errno sharing model with libc TLS.
- Risks & study notes: Explicitly rejects private-errno model used on some other targets.

## `sources/base-system/glibc/sysdeps/mach/hurd/dl-unistd.h`
- Purpose & integration: ld.so hidden declaration policy for unistd functions.
- Important symbols/config: only `__profil` declared hidden; most stubs must remain preemptible.
- Dependencies: rtld/libc symbol interposition design.
- Risks & study notes: Visibility mismatch can cause wrong implementation to stick post-bootstrap.

## `sources/base-system/glibc/sysdeps/mach/hurd/dup2.c`
- Purpose & integration: `dup2` implemented via `dup3`.
- Important symbols/config: uses sentinel `flags=-1` when `fd==fd2` to request dup2 semantics in `dup3`.
- Dependencies: Hurd `__dup3`.
- Risks & study notes: Special sentinel contract is non-obvious; both files must stay synchronized.

## `sources/base-system/glibc/sysdeps/mach/hurd/dup3.c`
- Purpose & integration: Core fd duplication logic with optional `O_CLOEXEC`.
- Important symbols/config: validates flags/`fd2`, manipulates dtable entries and Mach send-right refcounts for `port` and `ctty`.
- Dependencies: Hurd fd/port primitives, dtable lock, Mach `mach_port_mod_refs`.
- Risks & study notes: Refcount error unwinding and lock ordering are correctness-critical.

## `sources/base-system/glibc/sysdeps/mach/hurd/err_hurd.sub`
- Purpose & integration: Registers Hurd error subsystem for strerror mapping.
- Important symbols/config: `err_hurd_sub` mapping `_HURD_ERRNOS` to `_sys_errlist_internal`.
- Dependencies: Mach error subsystem infrastructure.
- Risks & study notes: Relies on generated errno range consistency.

## `sources/base-system/glibc/sysdeps/mach/hurd/err_map.h`
- Purpose & integration: Macro mapping Mach-style error to errno code component.
- Important symbols/config: `ERR_MAP(value) err_get_code(value)`.
- Dependencies: `<mach/error.h>`.
- Risks & study notes: Used by generic errno-name logic to normalize Hurd error values.

## `sources/base-system/glibc/sysdeps/mach/hurd/errname.c`
- Purpose & integration: Hurd-flavored errno-name implementation by including generic `stdio-common/errname.c` with `ERR_MAP`.
- Important symbols/config: `#define ERR_MAP(value) err_get_code(value)`.
- Dependencies: Mach error API + generic errname source.
- Risks & study notes: Include-based specialization; map macro must match errno encoding.

## `sources/base-system/glibc/sysdeps/mach/hurd/errno-loc.c`
- Purpose & integration: `__errno_location` handling for rtld vs libc.
- Important symbols/config: rtld weak function returns `rtld_errno`; non-rtld includes common csu version.
- Dependencies: build-time `IS_IN(rtld)` split.
- Risks & study notes: Early TLS unavailability in rtld is key design driver.

## `sources/base-system/glibc/sysdeps/mach/hurd/errnos.awk`
- Purpose & integration: Generates Hurd `bits/errno.h` from manual and Mach headers.
- Important symbols/config: parses `@errno{...}` plus Mach/MIG/device header defines; emits enum + macro defines + `_HURD_ERRNOS`.
- Dependencies: `manual/errno.texi`, dependency list from `errnos.d`, awk/sed pipeline in Makefile.
- Risks & study notes: Generation logic is complex; ordering/filters can affect numeric values and ABI-visible constants.

## `sources/base-system/glibc/sysdeps/mach/hurd/euidaccess.c`
- Purpose & integration: `euidaccess/eaccess` via `faccessat(...,AT_EACCESS)`.
- Important symbols/config: `__euidaccess`.
- Dependencies: faccessat common logic.
- Risks & study notes: Effective-ID semantics delegated to `faccessat`.

## `sources/base-system/glibc/sysdeps/mach/hurd/execve.c`
- Purpose & integration: `execve` wrapper to `execveat`.
- Important symbols/config: `__execve -> __execveat(AT_FDCWD,...,0)`.
- Dependencies: `execveat`.
- Risks & study notes: No direct exec logic here.

## `sources/base-system/glibc/sysdeps/mach/hurd/execveat.c`
- Purpose & integration: Hurd `execveat` implementation with absolute-path construction.
- Important symbols/config: `__file_name_lookup_at(...,O_EXEC)`, derives `abs_path` via `getcwd` or directory canonicalization, calls `_hurd_exec_paths`.
- Dependencies: Hurd lookup/fd helpers, getcwd/canonicalization, Mach port lifecycle.
- Risks & study notes: Relative path handling and memory cleanup are main correctness points.

## `sources/base-system/glibc/sysdeps/mach/hurd/f_setlk.c`
- Purpose & integration: Temporary fallback for POSIX record locking using `flock`.
- Important symbols/config: `__f_setlk` supports only whole-file-ish cases; many modes return `ENOTSUP`.
- Dependencies: `flock`, `lseek64`.
- Risks & study notes: Explicitly “WRONG semantics” per comments; compatibility stopgap until real RPCs.

## `sources/base-system/glibc/sysdeps/mach/hurd/f_setlk.h`
- Purpose & integration: Declaration for fallback lock helper.
- Important symbols/config: prototype `__f_setlk(...)`.
- Dependencies: included by `fcntl.c`.
- Risks & study notes: Interface stability needed while fallback remains.

## `sources/base-system/glibc/sysdeps/mach/hurd/faccessat.c`
- Purpose & integration: Full `faccessat`/`AT_EACCESS` support, including real-ID reauthentication path.
- Important symbols/config: shared helper `__faccessat_common`, error-mode callbacks (`seterrno` vs `noerrno`), complex real-ID auth setup `_hurd_id.rid_auth`.
- Dependencies: Hurd auth server RPCs, lookup/retry framework, id cache/locks, file access RPC.
- Risks & study notes: Security-sensitive; ID/port reauth logic and EINTR retry behavior are subtle.

## `sources/base-system/glibc/sysdeps/mach/hurd/fchdir.c`
- Purpose & integration: `fchdir` by replacing CWD init port from fd.
- Important symbols/config: `_hurd_change_directory_port_from_fd`.
- Dependencies: Hurd fd-to-port conversion helpers.
- Risks & study notes: Port/state semantics rather than syscall emulation.

## `sources/base-system/glibc/sysdeps/mach/hurd/fchflags.c`
- Purpose & integration: BSD-style file flags change via fd.
- Important symbols/config: direct `HURD_DPORT_USE(fd, __file_chflags(...))`.
- Dependencies: Hurd file RPC.
- Risks & study notes: Not internal-name-prefixed; API consistency caveat similar to `chflags`.

## `sources/base-system/glibc/sysdeps/mach/hurd/fchmod.c`
- Purpose & integration: `fchmod` via file RPC on fd port.
- Important symbols/config: `__fchmod`.
- Dependencies: Hurd fd layer.
- Risks & study notes: Straightforward wrapper; error mapping through `__hurd_dfail`.

## `sources/base-system/glibc/sysdeps/mach/hurd/fchmodat.c`
- Purpose & integration: `fchmodat` path lookup relative to fd and chmod RPC.
- Important symbols/config: `__file_name_lookup_at`.
- Dependencies: Hurd lookup + file RPC.
- Risks & study notes: Flag handling delegated to lookup helper.

## `sources/base-system/glibc/sysdeps/mach/hurd/fchown.c`
- Purpose & integration: `fchown` by fd port RPC.
- Important symbols/config: `__file_chown`.
- Dependencies: Hurd fd wrappers.
- Risks & study notes: Thin mapping.

## `sources/base-system/glibc/sysdeps/mach/hurd/fchownat.c`
- Purpose & integration: `fchownat` relative lookup + `__file_chown`.
- Important symbols/config: `__fchownat`.
- Dependencies: lookup-at helper.
- Risks & study notes: Similar to `fchmodat`, simple but path/flag correctness depends on lookup helper.

## `sources/base-system/glibc/sysdeps/mach/hurd/fcntl.c`
- Purpose & integration: Main Hurd `fcntl` implementation including duplication, flags, owner, and record locking.
- Important symbols/config: `__libc_fcntl`, `LOCKED` macro, 32/64 flock handling, cancellable blocking lock path, fallback to `__f_setlk` on missing RPC.
- Dependencies: Hurd fd/dtable, Mach port refs, `__file_record_lock`, cancellation framework.
- Risks & study notes: Complex switch with mixed local/RPC operations; lock/refcount and fallback semantics are key review points.

## `sources/base-system/glibc/sysdeps/mach/hurd/fcntl64.c`
- Purpose & integration: Marker file noting alias implementation in `fcntl.c`.
- Important symbols/config: comment-only.
- Dependencies: build system symbol aliasing.
- Risks & study notes: None beyond ensuring alias remains defined in main file.

## `sources/base-system/glibc/sysdeps/mach/hurd/fcntl_nocancel.c`
- Purpose & integration: Builds non-cancellable `fcntl` variant by macro-including `fcntl.c`.
- Important symbols/config: `#define NOCANCEL`, rename `__libc_fcntl` to `__fcntl_nocancel`.
- Dependencies: include-time macro specialization.
- Risks & study notes: Include-based duplication can diverge if `fcntl.c` assumptions change.

## `sources/base-system/glibc/sysdeps/mach/hurd/fdatasync.c`
- Purpose & integration: `fdatasync` via `__file_sync(data_only=1)`.
- Important symbols/config: cancellable RPC; maps `EOPNOTSUPP` to POSIX `EINVAL`.
- Dependencies: Hurd file RPC + cancellation.
- Risks & study notes: Server capability differences normalized by explicit error translation.

## `sources/base-system/glibc/sysdeps/mach/hurd/fdopendir.c`
- Purpose & integration: `fdopendir` creating DIR stream from existing Hurd fd.
- Important symbols/config: validates directory by lookup-under `"./"` with `O_DIRECTORY|O_NOTRANS`; delegates to `_hurd_fd_opendir`.
- Dependencies: Hurd fd/lookup, `opendir.c` helper.
- Risks & study notes: Uses fd pointer identity, not dup’d integer fd.

## `sources/base-system/glibc/sysdeps/mach/hurd/fexecve.c`
- Purpose & integration: Executes already-open file descriptor target.
- Important symbols/config: obtains executable port via `__dir_lookup("", O_EXEC)` then `_hurd_exec_paths`.
- Dependencies: Hurd proc/exec protocol.
- Risks & study notes: Retry-type sanity check can produce `EGRATUITOUS`; assumes exec should not return.

## `sources/base-system/glibc/sysdeps/mach/hurd/fgetxattr.c`
- Purpose & integration: fd-based extended attribute read.
- Important symbols/config: `_hurd_xattr_get`.
- Dependencies: Hurd xattr subsystem.
- Risks & study notes: Size updated in-place by RPC; caller must handle returned length semantics.

## `sources/base-system/glibc/sysdeps/mach/hurd/flistxattr.c`
- Purpose & integration: fd-based list xattrs.
- Important symbols/config: `_hurd_xattr_list`.
- Dependencies: Hurd xattr server.
- Risks & study notes: Same buffer sizing considerations as Linux APIs.

## `sources/base-system/glibc/sysdeps/mach/hurd/flock.c`
- Purpose & integration: advisory locking via `__file_lock`.
- Important symbols/config: `__flock`.
- Dependencies: Hurd fs RPC.
- Risks & study notes: Distinct from POSIX record locks (`fcntl` lock path).

## `sources/base-system/glibc/sysdeps/mach/hurd/fpathconf.c`
- Purpose & integration: `fpathconf` through `__io_pathconf`.
- Important symbols/config: returns `long`, errors via `__hurd_dfail`.
- Dependencies: Hurd io RPC.
- Risks & study notes: Name support depends on server implementation.

## `sources/base-system/glibc/sysdeps/mach/hurd/fremovexattr.c`
- Purpose & integration: fd-based remove xattr.
- Important symbols/config: `_hurd_xattr_remove`.
- Dependencies: Hurd xattr.
- Risks & study notes: Thin wrapper.

## `sources/base-system/glibc/sysdeps/mach/hurd/fsetxattr.c`
- Purpose & integration: fd-based set xattr.
- Important symbols/config: `_hurd_xattr_set(name,value,size,flags)`.
- Dependencies: Hurd xattr RPC.
- Risks & study notes: Flag semantics delegated fully to translator/server.

## `sources/base-system/glibc/sysdeps/mach/hurd/fstat.c`
- Purpose & integration: `fstat` via `fstat64` + conversion.
- Important symbols/config: includes `statconv.c`, uses `stat64_conv`.
- Dependencies: 64-bit stat RPC wrapper.
- Risks & study notes: Conversion overflow/field truncation behavior centralized in converter.

## `sources/base-system/glibc/sysdeps/mach/hurd/fstat64.c`
- Purpose & integration: direct fd stat RPC.
- Important symbols/config: `__io_stat` in `__fstat64`.
- Dependencies: Hurd fd port use macro.
- Risks & study notes: Basic thin wrapper; hidden symbol used internally.

## `sources/base-system/glibc/sysdeps/mach/hurd/fstatat.c`
- Purpose & integration: `fstatat` via `fstatat64` + conversion.
- Important symbols/config: includes `statconv.c`.
- Dependencies: `__fstatat64`.
- Risks & study notes: Same conversion caveats as `fstat`.

## `sources/base-system/glibc/sysdeps/mach/hurd/fstatat64.c`
- Purpose & integration: `fstatat64` core path lookup + `__io_stat`.
- Important symbols/config: reusable helper `__fstatat64_common(fd,filename,buf,at_flags,flags)`.
- Dependencies: `__file_name_lookup_at`, fstatat common header.
- Risks & study notes: Central point for additional wrappers (e.g., link-following variants) via `flags` arg.

## `sources/base-system/glibc/sysdeps/mach/hurd/fstatat_common.h`
- Purpose & integration: declaration for shared `fstatat64_common`.
- Important symbols/config: prototype with separate `at_flags` and lookup `flags`.
- Dependencies: used by other stat-at implementations.
- Risks & study notes: Header comment typo (`link_common.h`) is cosmetic.

## `sources/base-system/glibc/sysdeps/mach/hurd/fstatfs.c`
- Purpose & integration: `fstatfs` via `fstatfs64` + conversion.
- Important symbols/config: `statfs64_conv`.
- Dependencies: 64-bit implementation.
- Risks & study notes: Conversion correctness is key for large fs values.

## `sources/base-system/glibc/sysdeps/mach/hurd/fstatfs64.c`
- Purpose & integration: fs stats RPC wrapper.
- Important symbols/config: `__file_statfs`.
- Dependencies: Hurd fd/file RPC.
- Risks & study notes: Straight mapping.

## `sources/base-system/glibc/sysdeps/mach/hurd/fstatvfs.c`
- Purpose & integration: `fstatvfs` aliasing to `fstatfs` due to struct identity on Hurd.
- Important symbols/config: cast `(struct statfs*)buf`.
- Dependencies: struct layout assumptions.
- Risks & study notes: ABI assumption must remain true; otherwise dangerous cast.

## `sources/base-system/glibc/sysdeps/mach/hurd/fstatvfs64.c`
- Purpose & integration: 64-bit variant alias to `fstatfs64`.
- Important symbols/config: cast `(struct statfs64*)buf`.
- Dependencies: struct identity assumption.
- Risks & study notes: Same cast-layout caveat.

## `sources/base-system/glibc/sysdeps/mach/hurd/fsync.c`
- Purpose & integration: `fsync` via `__file_sync(data_only=0)`.
- Important symbols/config: cancellable RPC, maps `EOPNOTSUPP` to `EINVAL`.
- Dependencies: Hurd file sync RPC.
- Risks & study notes: Mirrors fdatasync behavior with full metadata intent.

## `sources/base-system/glibc/sysdeps/mach/hurd/ftruncate.c`
- Purpose & integration: truncate file via fd.
- Important symbols/config: `__file_set_size`.
- Dependencies: Hurd fd RPC.
- Risks & study notes: Basic wrapper.

## `sources/base-system/glibc/sysdeps/mach/hurd/ftruncate64.c`
- Purpose & integration: 64-bit truncate variant.
- Important symbols/config: same RPC `__file_set_size`.
- Dependencies: off64_t API.
- Risks & study notes: Server must support large sizes.

## `sources/base-system/glibc/sysdeps/mach/hurd/futimens.c`
- Purpose & integration: fd timestamp update with nanosecond API.
- Important symbols/config: converts via `utime-helper.c`; tries `__file_utimens`, falls back to `__file_utimes` on unsupported RPC.
- Dependencies: Hurd file RPC evolution compatibility.
- Risks & study notes: Fallback loses nanosecond precision.

## `sources/base-system/glibc/sysdeps/mach/hurd/futimes.c`
- Purpose & integration: fd timestamp update with timeval API.
- Important symbols/config: conversion helper; similar utimens->utimes fallback.
- Dependencies: same as futimens.
- Risks & study notes: Error code check uses `EMIG_BAD_ID`/`EOPNOTSUPP`; compatibility path important on older servers.

## `sources/base-system/glibc/sysdeps/mach/hurd/futimesat.c`
- Purpose & integration: path-relative futimes.
- Important symbols/config: lookup-at then `hurd_futimes(port,tvp)`.
- Dependencies: `utime-helper.c`, lookup-at.
- Risks & study notes: Delegates core behavior to shared helper; port cleanup straightforward.

## `sources/base-system/glibc/sysdeps/mach/hurd/fxstat.c`
- Purpose & integration: legacy `_fxstat` compat entrypoint.
- Important symbols/config: `LIB_COMPAT(...,GLIBC_2_33)`, version check against `_STAT_VER`.
- Dependencies: `__fstat` modern implementation.
- Risks & study notes: Compatibility shim; invalid version returns `EINVAL`.

## `sources/base-system/glibc/sysdeps/mach/hurd/fxstat64.c`
- Purpose & integration: legacy `_fxstat64` compat shim.
- Important symbols/config: `LIB_COMPAT(libc, GLIBC_2_1, GLIBC_2_33)`.
- Dependencies: `__fstat64`.
- Risks & study notes: Same version-gating behavior.

## `sources/base-system/glibc/sysdeps/mach/hurd/fxstatat.c`
- Purpose & integration: legacy `__fxstatat` compat shim.
- Important symbols/config: checks `_STAT_VER`, forwards to `__fstatat`.
- Dependencies: compatibility macros.
- Risks & study notes: Only built for old ABI window.

## `sources/base-system/glibc/sysdeps/mach/hurd/fxstatat64.c`
- Purpose & integration: legacy `__fxstatat64` compat shim.
- Important symbols/config: version check + forward to `__fstatat64`.
- Dependencies: same compat framework.
- Risks & study notes: Maintains old symbol contracts.

## `sources/base-system/glibc/sysdeps/mach/hurd/gai_misc.h`
- Purpose & integration: Hurd overrides for async getaddrinfo helper-thread handling.
- Important symbols/config: `__gai_start_notify_thread`, `__gai_create_helper_thread`, detached small-stack threads, signal-mask management.
- Dependencies: pthread internals (`pthreadP.h`), then `#include_next <gai_misc.h>`.
- Risks & study notes: Signal-mask discipline is critical to avoid signal handling side effects.

## `sources/base-system/glibc/sysdeps/mach/hurd/getclktck.c`
- Purpose & integration: runtime `CLK_TCK` provider for Hurd.
- Important symbols/config: returns `1000000`; compat symbol `__libc_clk_tck` for old ABI.
- Dependencies: Mach time unit assumptions.
- Risks & study notes: Historical compatibility preserved despite prior differing behavior.

## `sources/base-system/glibc/sysdeps/mach/hurd/getcwd.c`
- Purpose & integration: Canonical cwd/path reconstruction by walking parent directories and matching inode/identity ports.
- Important symbols/config: `__hurd_canonicalize_directory_name_internal`, `__getcwd`; dynamic buffer growth for GNU extension `getcwd(NULL,0)`.
- Dependencies: Hurd identity/lookup/readdir RPCs, port deallocation, vm buffer handling.
- Risks & study notes: Complex and performance-heavy; handles mount points/unlinked dirs with nuanced logic. Good target for focused correctness tests.

## `sources/base-system/glibc/sysdeps/mach/hurd/getcwd.h`
- Purpose & integration: declaration for canonicalization helper.
- Important symbols/config: `__hurd_canonicalize_directory_name_internal(file_t,...)`.
- Dependencies: used by execveat and other internal callers.
- Risks & study notes: Internal API; keep signature stable with implementation.

## `sources/base-system/glibc/sysdeps/mach/hurd/getdents.c`
- Purpose & integration: uses generic `dirent/getdents.c`.
- Important symbols/config: include-only redirection.
- Dependencies: generic dirent implementation.
- Risks & study notes: Hurd-specific behavior comes from dirstream conventions.

## `sources/base-system/glibc/sysdeps/mach/hurd/getdomain.c`
- Purpose & integration: reads NIS domain from `/etc/nisdomain`.
- Important symbols/config: `_hurd_get_host_config`.
- Dependencies: `hurdhost.h` helper.
- Risks & study notes: File-based config model; no dedicated kernel/proc RPC here.

## `sources/base-system/glibc/sysdeps/mach/hurd/getdtsz.c`
- Purpose & integration: reports current soft RLIMIT_NOFILE as descriptor table size.
- Important symbols/config: reads `_hurd_rlimits[RLIMIT_NOFILE]`; maps `RLIM_INFINITY` to `-1`.
- Dependencies: rlimit lock/state.
- Risks & study notes: Semantic choice aligns with `sysconf` expectations.

## `sources/base-system/glibc/sysdeps/mach/hurd/getegid.c`
- Purpose & integration: effective gid retrieval from Hurd ID cache.
- Important symbols/config: `_hurd_check_ids`, chooses `gen.gids[0]` fallback to real gid, EINTR retry loop.
- Dependencies: `_hurd_id` state and lock.
- Risks & study notes: Fails with `EGRATUITOUS` if ID sets malformed/missing.

## `sources/base-system/glibc/sysdeps/mach/hurd/getentropy.c`
- Purpose & integration: `getentropy` layered on `getrandom`.
- Important symbols/config: enforces 256-byte max (`EIO`), loops until full buffer, handles EINTR.
- Dependencies: `__getrandom`.
- Risks & study notes: Explicitly non-cancellation point; zero-byte read treated as error.

## `sources/base-system/glibc/sysdeps/mach/hurd/geteuid.c`
- Purpose & integration: effective uid retrieval from ID cache.
- Important symbols/config: `gen.uids[0]` fallback logic, EINTR retry.
- Dependencies: `_hurd_id`.
- Risks & study notes: Same malformed-ID edge handling as gid counterpart.

## `sources/base-system/glibc/sysdeps/mach/hurd/getgid.c`
- Purpose & integration: real gid retrieval.
- Important symbols/config: uses `_hurd_id.aux.gids[0]`, EINTR retry.
- Dependencies: ID cache and lock.
- Risks & study notes: Returns `EGRATUITOUS` on impossible missing-real-gid state.

## `sources/base-system/glibc/sysdeps/mach/hurd/getgroups.c`
- Purpose & integration: fetches supplementary/effective group list from cached IDs.
- Important symbols/config: validates `n>=0`; copies gids to stack before unlocking to avoid user-memory faults while locked.
- Dependencies: critical section lock helper + `_hurd_id`.
- Risks & study notes: Careful lock/memory-fault avoidance pattern; returns `EINVAL` if caller buffer too small.

## `sources/base-system/glibc/sysdeps/mach/hurd/gethostid.c`
- Purpose & integration: host ID from `/etc/hostid` hex text.
- Important symbols/config: `_hurd_get_host_config`, `strtol(...,16)`.
- Dependencies: file-based host config helper.
- Risks & study notes: Comment notes this is not hardware-derived; compatibility rather than strong identity source.

## `sources/base-system/glibc/sysdeps/mach/hurd/gethostname.c`
- Purpose & integration: hostname from `/etc/hostname`.
- Important symbols/config: `__gethostname`.
- Dependencies: `_hurd_get_host_config`.
- Risks & study notes: Simple file-backed behavior.

## `sources/base-system/glibc/sysdeps/mach/hurd/getitimer.c`
- Purpose & integration: temporary ITIMER_REAL implementation using shared globals; others unsupported.
- Important symbols/config: extern timer state from `__setitmr.c`, `subtract_timeval`, computes elapsed via `host_get_time`.
- Dependencies: global timer state lock, Mach host time.
- Risks & study notes: Marked “temporary cheezoid”; timing glitches and limited timer type support are known limitations.

## `sources/base-system/glibc/sysdeps/mach/hurd/getlogin.c`
- Purpose & integration: non-reentrant login name via proc server.
- Important symbols/config: static `string_t login`; `__proc_getlogin`.
- Dependencies: PROC port RPC.
- Risks & study notes: Static buffer overwritten on each call, as expected for non-_r API.

## `sources/base-system/glibc/sysdeps/mach/hurd/getlogin_r.c`
- Purpose & integration: reentrant login retrieval.
- Important symbols/config: local `string_t login`, length check with `ERANGE`.
- Dependencies: same proc RPC as non-reentrant variant.
- Risks & study notes: returns errno value directly per `_r` convention.

## `sources/base-system/glibc/sysdeps/mach/hurd/getpeername.c`
- Purpose & integration: retrieves peer socket address via Hurd socket/address ports.
- Important symbols/config: `__socket_peername` + `__socket_whatis_address`, careful sa_family write respecting short buffers.
- Dependencies: socket translator RPCs, VM deallocation for out-of-line buffers.
- Risks & study notes: Buffer-length/family-field partial-write logic is subtle and defensive.

## `sources/base-system/glibc/sysdeps/mach/hurd/getpgid.c`
- Purpose & integration: process group lookup (`pid==0` fast path via cached `_hurd_pgrp`).
- Important symbols/config: `__proc_getpgrp` for explicit pid.
- Dependencies: proc server port.
- Risks & study notes: cache read assumes atomic word access.

## `sources/base-system/glibc/sysdeps/mach/hurd/getpid.c`
- Purpose & integration: fast `getpid` from cached global.
- Important symbols/config: returns `_hurd_pid`.
- Dependencies: pid cache maintained elsewhere (e.g., fork/exec notifications).
- Risks & study notes: no RPC; correctness depends on cache update paths.

## `sources/base-system/glibc/sysdeps/mach/hurd/getppid.c`
- Purpose & integration: fast `getppid` from cache.
- Important symbols/config: returns `_hurd_ppid`.
- Dependencies: proc-notification update paths.
- Risks & study notes: same atomic-cache assumption.

## `sources/base-system/glibc/sysdeps/mach/hurd/getpriority.c`
- Purpose & integration: maps process/task Mach base priority to Unix nice value.
- Important symbols/config: iterates target set via `_hurd_priority_which_map`, collects max priority from procinfo/taskinfo, converts with `MACH_PRIORITY_TO_NICE`.
- Dependencies: proc server info RPCs, Mach taskinfo structs.
- Risks & study notes: mixed buffer allocation/VM deallocation and optional taskinfo fields make error handling nontrivial.

## `sources/base-system/glibc/sysdeps/mach/hurd/getrandom-internal.h`
- Purpose & integration: early-init hook for getrandom internals.
- Important symbols/config: `__getrandom_early_init` calls `__mach_init()`.
- Dependencies: Mach RPC initialization.
- Risks & study notes: ensures entropy path can RPC during early startup.

## `sources/base-system/glibc/sysdeps/mach/hurd/getrandom.c`
- Purpose & integration: Hurd `getrandom` using `/dev/random` or `/dev/urandom` translators with cached ports.
- Important symbols/config: per-flag cached ports (`random_server`, `urandom_server`, nonblock variants), rwlock-protected lazy reopen, special self-host check via `__trivfs_server_name`.
- Dependencies: file translator lookup, `__io_read`, Mach port validity/ref handling, VM buffer copyback.
- Risks & study notes: Robustness around dead cached ports and out-of-line buffers is central; returns `ENOSYS` if translators unavailable.

## `sources/base-system/glibc/sysdeps/mach/hurd/getresgid.c`
- Purpose & integration: returns real/effective/saved gid triplet.
- Important symbols/config: derives from `_hurd_id` (`aux` as real/saved source, `gen` for effective), EINTR retry.
- Dependencies: ID cache/lock.
- Risks & study notes: behavior on missing IDs intentionally maps to `EGRATUITOUS`.

## `sources/base-system/glibc/sysdeps/mach/hurd/getresuid.c`
- Purpose & integration: returns real/effective/saved uid triplet.
- Important symbols/config: same pattern as gid version.
- Dependencies: `_hurd_id`.
- Risks & study notes: same edge/error model.

## `sources/base-system/glibc/sysdeps/mach/hurd/getrlimit.c`
- Purpose & integration: gets resource limits from cached `_hurd_rlimits`.
- Important symbols/config: validates pointer/resource index; lock-protected copy.
- Dependencies: rlimit shared state.
- Risks & study notes: local cache, no immediate kernel RPC.

## `sources/base-system/glibc/sysdeps/mach/hurd/getrusage.c`
- Purpose & integration: `getrusage` for self via Mach task info, children via optional proc RPC.
- Important symbols/config: `RUSAGE_SELF` uses basic/events/thread-times info; `RUSAGE_CHILDREN` gated by `HAVE_HURD_PROC_GETCHILDREN_RUSAGE`.
- Dependencies: Mach task_info APIs, configure-time RPC feature test.
- Risks & study notes: Some fields are approximate mappings from Mach stats; unsupported child RPC yields zeros.

## `sources/base-system/glibc/sysdeps/mach/hurd/getsid.c`
- Purpose & integration: session ID lookup via proc server.
- Important symbols/config: `pid==0` maps to `_hurd_pid` first.
- Dependencies: `__proc_getsid`.
- Risks & study notes: thin RPC wrapper.

## `sources/base-system/glibc/sysdeps/mach/hurd/getsockname.c`
- Purpose & integration: local socket address retrieval.
- Important symbols/config: `__socket_name` + `__socket_whatis_address`; writes `sa_family`.
- Dependencies: Hurd socket/address ports, VM buffer handling.
- Risks & study notes: Similar to `getpeername` but with slightly simpler family write path.

