# Research: sources/base-system/glibc/hurd/RPC_gsync_wait_intr.c

Source group: `group-002295-b20597996e80`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/hurd/Depend`
- Purpose: build-order hint; ensures `mach` subdir builds before `hurd`.
- Key config: single entry `mach`.
- Integration: avoids slow fallback path where missing generated headers trigger extra make passes.
- Risks/study notes: ordering is correctness/perf-sensitive because many Hurd headers are generated.

### `sources/base-system/glibc/hurd/Makefile`
- Purpose: main build manifest for Hurd libc subdir (routines, MIG interfaces, tests, generated inline wrappers).
- Key symbols/config: `interface-library := libhurduser`, `user-interfaces`, `server-interfaces`, `routines`, `MIGFLAGS-*`, symbol-compat routine `compat-20`.
- Dependencies/integration: includes `../Makeconfig`, `../mach/Machrules`, `../Rules`; relies on Mach/Hurd MIG generation and shared thread library.
- Risks/study notes: many generated artifacts and per-object flags (`no-stack-protector`, frame-pointer, MIG macro injection) are easy to break with refactors.

### `sources/base-system/glibc/hurd/Notes`
- Purpose: historical developer notes listing env vars and exported helper APIs.
- Key items: `CORESERVER`, `COREFILE`, `GNUTARGET`; functions like `openport`, `fopenport`, `pid2task`, path lookup helpers.
- Integration: maps to symbols later versioned/exported in `Versions`.
- Risks/study notes: partially stale wording (`envariables`, older names like `getuids`), so treat as orientation, not source of truth.

### `sources/base-system/glibc/hurd/RPC_gsync_wait_intr.c`
- Purpose: builds interruptible variant of gsync wait RPC stubs by macro-renaming.
- Key symbols: `#define gsync_wait gsync_wait_intr`, `#define __gsync_wait __gsync_wait_intr`, then include shared implementation.
- Integration: plugs into low-level lock timed/interruptible waits.
- Risks/study notes: macro-include pattern is compact but brittle if base file names/signatures change.

### `sources/base-system/glibc/hurd/Versions`
- Purpose: symbol version script for Hurd-specific libc exports.
- Key symbols/config: version blocks `GLIBC_2.0`..`GLIBC_2.34`, `HURD_CTHREADS_0.3`, `GLIBC_PRIVATE`.
- Integration: controls ABI compatibility (including quasi-internal symbols used across libc/librt/libpthread).
- Risks/study notes: accidental symbol move/removal is ABI break; private symbol usage indicates tight inter-library coupling.

### `sources/base-system/glibc/hurd/alloc-fd.c`
- Purpose: allocate/find free `struct hurd_fd` slot with locking and table growth.
- Key symbols: `_hurd_alloc_fd`, `_hurd_dtable`, `_hurd_dtablesize`, `_hurd_rlimits[RLIMIT_OFILE]`.
- Dependencies/integration: uses critical sections + `_hurd_dtable_lock` + per-fd spinlock; cooperates with `hurdmalloc` and FD table code.
- Risks/study notes: tricky lock/error paths; integer-overflow check and realloc-shrink loop are important safety points.

### `sources/base-system/glibc/hurd/catch-exc.c`
- Purpose: Mach exception server entrypoint converting exceptions into POSIX signal posts.
- Key symbols: `_S_catch_exception_raise`, `_hurd_exception2signal`, `_hurd_internal_post_signal`.
- Dependencies/integration: called by microkernel via MIG; interacts with per-thread sigstate and signal thread.
- Risks/study notes: lock-corruption recovery path indicates fault-tolerance for library bugs; state-identity RPC flavors are unimplemented (`abort()`).

### `sources/base-system/glibc/hurd/catch-signal.c`
- Purpose: helper framework to run operations with temporary signal preemptors; used for “safe” memory ops.
- Key symbols: `__hurd_catch_signal`, `hurd_safe_memset/copyin/copyout/memmove`.
- Dependencies/integration: manipulates `ss->preemptors`; relies on `setjmp/sigsetjmp` and signal delivery internals.
- Risks/study notes: preemptor stack discipline is strict (`assert` on pop order); faults return error via jump instead of crashing.

### `sources/base-system/glibc/hurd/compat-20.c`
- Purpose: legacy symbol shim for GLIBC_2.0 ABI.
- Key symbols: `_hurd_proc_init_compat_20`, `compat_symbol(...)`.
- Integration: only built when shared-lib compatibility window applies.
- Risks/study notes: removable only with soname bump; keeps old binaries runnable.

### `sources/base-system/glibc/hurd/ctty-input.c`
- Purpose: execute read-like RPC with job-control handling for background tty access.
- Key symbols: `_hurd_ctty_input`, `EBACKGROUND`, `SIGTTIN`, `SA_RESTART`.
- Dependencies/integration: uses thread sigstate and `_hurd_sig_post` to process-group signal.
- Risks/study notes: loop/retry semantics depend on signal disposition and orphaned state; RPC error-on-signal behavior is nuanced.

### `sources/base-system/glibc/hurd/ctty-output.c`
- Purpose: write-like counterpart of ctty input handling (`SIGTTOU` logic).
- Key symbols: `_hurd_ctty_output`, checks blocked/ignored `SIGTTOU`.
- Dependencies/integration: same signal/ctty integration path as input helper.
- Risks/study notes: correctness depends on re-checking handler flags each loop iteration.

### `sources/base-system/glibc/hurd/dtable.c`
- Purpose: core file-descriptor table lifecycle (init, getdport backend, fork/pgrp/auth hooks).
- Key symbols: `_hurd_dtable_lock`, `_hurd_dtable`, `_hurd_getdport_fn`, hook handlers (`fork_child_dtable`, `ctty_new_pgrp`, `reauth_dtable`).
- Dependencies/integration: central integration point for fd, signal, proc/pgrp, auth reauthentication, and startup init ports.
- Risks/study notes: high concurrency complexity with critical sections and retries on `EINTR`; many assumptions about lock ordering and hook timing.

### `sources/base-system/glibc/hurd/exc2signal.c`
- Purpose: generic exception-to-signal translation template.
- Key symbols: `_hurd_exception2signal`.
- Dependencies/integration: consumed by exception handlers (`catch-exc`, `hurdfault`).
- Risks/study notes: hard `#error` makes clear this file is stub-only; real machine-specific implementation must exist under sysdeps.

### `sources/base-system/glibc/hurd/faultexc.defs`
- Purpose: MIG defs include for specialized fault exception server with custom prefix.
- Key config: includes `<mach/exc.defs>`.
- Integration: generated into `faultexc_server.*` used by `hurdfault.c`.
- Risks/study notes: behavior depends on build flag `-prefix _hurdsig_fault_`.

### `sources/base-system/glibc/hurd/fchroot.c`
- Purpose: implement `fchroot(fd)` by deriving directory port and reparenting.
- Key symbols: `fchroot`, `__file_name_lookup_under`, `__file_reparent`, `_hurd_ports[INIT_PORT_CRDIR]`.
- Dependencies/integration: fd-to-port path plus init port replacement.
- Risks/study notes: consumes/deallocates Mach ports carefully; failure propagates via `__hurd_fail`.

### `sources/base-system/glibc/hurd/fcntl-internal.h`
- Purpose: internal flag translation helpers between `SOCK_*` and `O_*`.
- Key symbols: `_Static_assert` invariants, `sock_to_o_flags`, `o_to_sock_flags`.
- Integration: shared utility for socket-related fcntl/open behavior.
- Risks/study notes: compile-time assertions enforce ABI/layout assumptions; platform drift would fail build early.

### `sources/base-system/glibc/hurd/fd-cleanup.c`
- Purpose: pthread-cancel cleanup for fd port-use helper.
- Key symbols: `_hurd_fd_port_use_cleanup`.
- Dependencies/integration: called during unwinding to release normal and ctty userlinks.
- Risks/study notes: small but critical for avoiding leaked references on cancellation paths.

### `sources/base-system/glibc/hurd/fd-close.c`
- Purpose: close a `struct hurd_fd` cell atomically.
- Key symbols: `_hurd_fd_close`, `_hurd_port_locked_set`, `_hurd_port_set`.
- Dependencies/integration: uses fd lock and critical section; shared close primitive for higher-level APIs.
- Risks/study notes: must clear ctty then main port while lock held.

### `sources/base-system/glibc/hurd/fd-read.c`
- Purpose: fd read helper with ctty/job-control semantics and OOL-buffer handling.
- Key symbols: `_hurd_fd_read`, `_hurd_ctty_input`, `__io_read`.
- Dependencies/integration: used by read-like libc calls; integrates cancel-aware fd-port macro.
- Risks/study notes: defends against buggy servers returning too-large lengths; copies/deallocates VM buffers safely.

### `sources/base-system/glibc/hurd/fd-write.c`
- Purpose: fd write helper with ctty/job-control semantics.
- Key symbols: `_hurd_fd_write`, `_hurd_ctty_output`, `__io_write`.
- Dependencies/integration: write-path counterpart to `fd-read.c`.
- Risks/study notes: sanity-checks server-reported byte count.

### `sources/base-system/glibc/hurd/fopenport.c`
- Purpose: create `FILE*` stream over Mach IO port via cookie I/O hooks.
- Key symbols: `__fopenport`, `readio/writeio/seekio/closeio`, `_IO_fopencookie`.
- Dependencies/integration: bridges Hurd RPC IO to stdio; validates access mode through `__io_get_openmodes`.
- Risks/study notes: ownership is transfer-like (dealloc on close); mode parsing is minimal and strict.

### `sources/base-system/glibc/hurd/get-host.c`
- Purpose: read host config item from file contents with normalization.
- Key symbols: `_hurd_get_host_config`.
- Dependencies/integration: path lookup via `__hurd_file_name_lookup`; used by hostname-like getters.
- Risks/study notes: treats `ENOENT` as empty value; can return `ENAMETOOLONG` if caller buffer too small.

### `sources/base-system/glibc/hurd/getdport.c`
- Purpose: provide `getdport` even without full dtable linkage.
- Key symbols: weak `_hurd_getdport_fn`, `__getdport`.
- Dependencies/integration: delegates to dtable backend when present; otherwise uses startup `_hurd_init_dtable`.
- Risks/study notes: subtle boundary check (`fd > _hurd_init_dtablesize`); compatibility fallback logic is intentional.

### `sources/base-system/glibc/hurd/geteuids.c`
- Purpose: fetch effective uid set.
- Key symbols: `geteuids`, `_hurd_check_ids`, `_hurd_id.lock`.
- Dependencies/integration: ID cache subsystem and critical-section retry-on-`EINTR` pattern.
- Risks/study notes: copies IDs to stack before releasing lock to avoid user-memory fault under lock.

### `sources/base-system/glibc/hurd/getumask.c`
- Purpose: simple getter for cached umask.
- Key symbol: `getumask` returns `_hurd_umask`.
- Integration: used by Hurd-specific callers needing umask without syscall path.
- Risks/study notes: relies on `_hurd_umask` coherence managed elsewhere.

### `sources/base-system/glibc/hurd/hurd-raise.c`
- Purpose: queue signal to current thread and wake signal thread.
- Key symbols: `_hurd_raise_signal`, `ss->pending`, `__msg_sig_post(_hurd_msgport,0,...)`.
- Dependencies/integration: internal signal-routing primitive used by other subsystems.
- Risks/study notes: deliberately posts poll request (`signo==0`) instead of direct delivery to preserve target-thread semantics.

### `sources/base-system/glibc/hurd/hurd.h`
- Purpose: primary internal/public Hurd libc header (types, globals, APIs, macros).
- Key symbols/config: `__hurd_fail` mapping, init-port helpers (`__USEPORT`), exec/process/signal/fd/socket APIs.
- Dependencies/integration: includes Mach + MIG + Hurd interface headers; shared across nearly all Hurd sources.
- Risks/study notes: very broad contract surface; changes here ripple widely and can affect ABI/inlining behavior.

### `sources/base-system/glibc/hurd/hurdauth.c`
- Purpose: auth-manipulation RPC handlers (`msg_add_auth`, `msg_del_auth`) and secure-ref checks.
- Key symbols: `_hurd_refport_secure_p`, `_S_msg_add_auth`, `_S_msg_del_auth`, `__setauth`.
- Dependencies/integration: ties msg server RPCs to ID cache and auth server APIs.
- Risks/study notes: dense memory-management and ID-set merge logic; appears to have suspicious uid/gid loop mixups worth audit.

### `sources/base-system/glibc/hurd/hurdchdir.c`
- Purpose: helper to replace directory port from pathname with directory/search validation.
- Key symbols: `_hurd_change_directory_port_from_name`.
- Dependencies/integration: used by `chdir/chroot`-style setters; calls `__file_name_lookup` on `name + "/."`.
- Risks/study notes: empty-string special-case returns `ENOENT` per POSIX behavior.

### `sources/base-system/glibc/hurd/hurdexec.c`
- Purpose: heavy-lift implementation of exec handoff (`_hurd_exec_paths`) including ports, dtable, signals, auth reauth.
- Key symbols: `_hurd_exec_paths`, `_hurd_exec`(deprecated wrapper), `please_dealloc`, reauth flow, `__file_exec_paths`.
- Dependencies/integration: central integration across fd table, ID/auth, signal mask/state, proc ports, RPC compatibility fallback.
- Risks/study notes: very high complexity and many failure paths; retry on `EINTR`, port ownership rules, and lock boundaries are critical.

### `sources/base-system/glibc/hurd/hurdfault.c`
- Purpose: fault-recovery framework for signal thread exceptions.
- Key symbols: `_hurdsig_fault_*` handlers, `_hurdsig_fault_init`, `_hurdsig_fault_env`, preemptor.
- Dependencies/integration: uses proc-server exception forwarding + MIG-generated `faultexc_server`.
- Risks/study notes: fatal on unexpected signal-thread fault; architecture-specific message sizing in local buffer is fragile.

### `sources/base-system/glibc/hurd/hurdfault.h`
- Purpose: macros/API for wrapping signal-thread code regions that may fault.
- Key symbols: `_hurdsig_catch_fault`, `_hurdsig_end_catch_fault`, `_hurdsig_catch_memory_fault`.
- Dependencies/integration: used by signal/fault handling internals.
- Risks/study notes: setjmp-style control flow requires strict pairing and careful side-effect handling.

### `sources/base-system/glibc/hurd/hurdfchdir.c`
- Purpose: helper to set directory port from an open fd.
- Key symbols: `_hurd_change_directory_port_from_fd`, `HURD_PORT_USE`, retry on `EINTR`.
- Dependencies/integration: fd-layer + directory lookup-under `"."` for validation.
- Risks/study notes: explicit retry loop for interrupted critical-section RPC.

### `sources/base-system/glibc/hurd/hurdhost.h`
- Purpose: declarations for host-config file get/set helpers.
- Key symbols: `_hurd_get_host_config`, `_hurd_set_host_config`.
- Integration: shared by get/set hostname/domainname style code.
- Risks/study notes: defines semantic contract (`ENAMETOOLONG` on truncation).

### `sources/base-system/glibc/hurd/hurdid.c`
- Purpose: maintain cached auth ID sets and refresh logic.
- Key symbols: `_hurd_id`, `_hurd_check_ids`, `init_id` preinit hook.
- Dependencies/integration: used by auth, credential, exec paths.
- Risks/study notes: owns VM deallocation for fetched ID vectors; lock must be held by callers.

### `sources/base-system/glibc/hurd/hurdinit.c`
- Purpose: initialize Hurd libc runtime from exec-startup arrays; later proc/signal thread bootstrap.
- Key symbols: `_hurd_init`, `_hurd_libc_proc_init`, `_hurd_new_proc_init`, `_hurd_setproc`.
- Dependencies/integration: orchestrates ports/int arrays, hooks, pthread minimal init, signal/fault setup.
- Risks/study notes: multi-phase init sequencing is delicate; deallocation of startup arrays happens only after proc init path.

### `sources/base-system/glibc/hurd/hurdioctl.c`
- Purpose: libc-side ioctl dispatch/handlers for requests not delegated directly.
- Key symbols: `_hurd_lookup_ioctl_handler`, handlers for `FIONREAD`, `FIONBIO`, `FIO*`, `TIOCSCTTY`, `SIOCGIFCONF`, etc.
- Dependencies/integration: touches fd ports, ctty installation, term/pfinet protocols, symbol-set registration macros.
- Risks/study notes: mixed responsibilities and lock-sensitive ctty updates; subtle interactions with pgrp-change hooks.

### `sources/base-system/glibc/hurd/hurdkill.c`
- Purpose: implement signal posting to pid or process groups through proc/msg ports.
- Key symbols: `_hurd_sig_post`, `kill_pid` helper, `__proc_getpgrppids`.
- Dependencies/integration: proc server enumeration + msg server `__msg_sig_post`.
- Risks/study notes: handles races where targets exit mid-iteration; self-signaling deferred to end for group operations.

### `sources/base-system/glibc/hurd/hurdlock.c`
- Purpose: Hurd low-level timed and robust lock helpers built on gsync waits.
- Key symbols: `__lll_abstimed_*`, `__lll_robust_*`, `compute_reltime`, `valid_pid`.
- Dependencies/integration: consumed by synchronization primitives and pthread internals.
- Risks/study notes: robust locks are polling-based (no kernel robust support), so latency/perf and race behavior need scrutiny.

### `sources/base-system/glibc/hurd/hurdlock.h`
- Purpose: lock helper declarations/macros and gsync-based wait/wake wrappers.
- Key symbols/config: `LLL_WAITERS`, `LLL_OWNER_MASK`, `__lll_timed_wait*`, optional-clock vararg macros.
- Dependencies/integration: header API layer over Mach `lowlevellock.h` and gsync RPCs.
- Risks/study notes: macro-heavy interface; correctness depends on bit-layout assumptions and caller discipline.

### `sources/base-system/glibc/hurd/hurdlookup.c`
- Purpose: core pathname lookup/split utilities with retry semantics and wrappers.
- Key symbols: `__hurd_file_name_lookup`, `__hurd_*_split`, `lookup_error`, `file_name_lookup*`.
- Dependencies/integration: central path-resolution backend used across libc Hurd syscalls.
- Risks/study notes: flag transformations (`O_NOFOLLOW` -> `O_NOTRANS`, directory slash enforcement) are behavior-critical.

### `sources/base-system/glibc/hurd/hurdmalloc.c`
- Purpose: internal thread-safe allocator (legacy Mach allocator) for Hurd-internal code.
- Key symbols: custom `malloc/free/realloc`, bucketed free lists, fork hooks `_hurd_malloc_fork_*`.
- Dependencies/integration: activated via `hurdmalloc.h` macro remapping; preinit hook initializes locks.
- Risks/study notes: old allocator with assertions/check fields; maintenance risk vs modern malloc, but isolated for internal use.

### `sources/base-system/glibc/hurd/hurdmalloc.h`
- Purpose: temporary shim remapping `malloc/realloc/free` to Hurd internal allocator symbols.
- Key symbols: macros redefining `malloc` -> `_hurd_malloc`, etc.
- Dependencies/integration: included by Hurd-internal sources needing cthreads-safe allocation semantics.
- Risks/study notes: macro substitution can surprise refactors/includes; explicitly marked as temporary hack.

### `sources/base-system/glibc/hurd/hurdmsg.c`
- Purpose: message server RPC handlers for init ports/ints, fd transfer, environment, dtable.
- Key symbols: `_S_msg_*` family (`get/set_init_port`, `get/set_fd`, `get/set_environment`, etc.), `AUTHCHECK`.
- Dependencies/integration: major control-plane interface exposed through Hurd msg protocol.
- Risks/study notes: many port-right ownership transitions and VM allocations; any mismatch can leak rights or break security checks.

### `sources/base-system/glibc/hurd/hurdpid.c`
- Purpose: process ID state caching and proc notification handler for ID changes.
- Key symbols: `_hurd_pid/_hurd_ppid/_hurd_pgrp`, `_S_msg_proc_newids`, `_hurd_pids_changed_stamp`.
- Dependencies/integration: proc-subinit hook and pgrp-changed hook notifications.
- Risks/study notes: wakeup via low-level lock stamp; consumers must handle concurrent pgrp updates.

### `sources/base-system/glibc/hurd/hurdports.c`
- Purpose: small typed wrappers around generic `_hurd_ports_get/_set`.
- Key symbols: `getproc/setproc`, `getcwdir/setcwdir`, `getauth/setauth`, etc. via macros.
- Dependencies/integration: convenience layer over init port table.
- Risks/study notes: thin wrappers, but error mapping funnels through `__hurd_fail`.

### `sources/base-system/glibc/hurd/hurdprio.c`
- Purpose: map priority operations over process/group/user sets.
- Key symbols: `_hurd_priority_which_map`, handling `PRIO_PROCESS/PRIO_PGRP/PRIO_USER`.
- Dependencies/integration: uses proc server enumeration and optional procinfo fetch.
- Risks/study notes: dynamic buffers from proc RPCs must be unmapped correctly; per-user scan can be expensive.

### `sources/base-system/glibc/hurd/hurdrlimit.c`
- Purpose: initialize/manage process resource limit cache.
- Key symbols: `_hurd_rlimits`, `_hurd_rlimit_lock`, `init_rlimit`.
- Dependencies/integration: preinit hook; consulted by fd allocation and other resource-sensitive code.
- Risks/study notes: initialized-data trick to force linker inclusion is non-obvious but intentional.

### `sources/base-system/glibc/hurd/hurdselect.c`
- Purpose: shared backend for `select`/`poll` with Mach async `io_select` requests.
- Key symbols: `_hurd_select`, per-fd request state `d[]`, signal-suspend integration, timeout handling.
- Dependencies/integration: bridges fd table, signal mask manipulation, Mach message receive loop.
- Risks/study notes: very complex state machine (timeouts, EINTR, partial replies, error synthesis); high regression risk.

### `sources/base-system/glibc/hurd/hurdsig.c`
- Purpose: core Hurd signal subsystem (sigstate management, delivery policy, RPC aborting, signal thread bootstrap).
- Key symbols: `_hurd_thread_sigstate`, `_hurd_internal_post_signal`, `_S_msg_sig_post*`, `_hurdsig_init`, `_hurdsig_abort_rpcs`.
- Dependencies/integration: deepest integration point across threads, proc server, exceptions, RPC/mach messaging, core dump server.
- Risks/study notes: extremely intricate concurrency and control-flow (locks + thread state rewriting + setjmp fault guards); primary hotspot for subtle bugs.

### `sources/base-system/glibc/hurd/hurdsock.c`
- Purpose: cache and resolve socket-domain server ports from `/servers/socket/<domain>`.
- Key symbols: `_hurd_socket_server`, cache `servers[]`, `dead` refresh flag.
- Dependencies/integration: used by socket syscalls to locate protocol translators.
- Risks/study notes: cache resizing/error behavior under lock is subtle; `dead` handling depends on callers retrying on server death codes.

### `sources/base-system/glibc/hurd/hurdsocket.h`
- Purpose: tiny socket helper macro for safe `sun_path` duplication with bounded length.
- Key symbol: `_hurd_sun_path_dupa(addr,len)`.
- Dependencies/integration: supports unix-domain socket address parsing.
- Risks/study notes: relies on caller-provided `len` correctness and `strndupa` stack allocation semantics.

