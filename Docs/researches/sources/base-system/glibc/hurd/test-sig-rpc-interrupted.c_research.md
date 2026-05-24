# Research: sources/base-system/glibc/hurd/test-sig-rpc-interrupted.c

Source group: `group-002296-7401be00bc32`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/hurd/hurdstartup.c`
- **Purpose:** Early Hurd process entry path; obtains startup metadata from exec server or stack fallback, then calls libc/main trampoline.
- **Important symbols/config:** `_hurd_startup`, globals `_hurd_init_dtable` / `_hurd_init_dtablesize`, `struct hurd_startup_data`, `EXEC_STACK_ARGS`, `LOSE`.
- **Dependencies:** Mach task/port/vm RPCs, `__exec_startup_get_info`, argz helpers, Hurd startup ABI layout (`argc/argv/envp/data` contiguous).
- **Integration role:** Bridges kernel/exec-server bootstrap state into libc runtime conventions used by later Hurd subsystems.
- **Risks:** Complex fallback/relocation logic around argv/envp/data layout; sensitive to ABI assumptions and port lifetime handling.
- **Study notes:** Trace three branches: full exec RPC success, stack-args path, and bootstrap failure zeroed-data path.

### `sources/base-system/glibc/hurd/hurdstartup.h`
- **Purpose:** Declares startup data ABI and `_hurd_startup` interface.
- **Important symbols/config:** `struct hurd_startup_data` fields (ports, fd table, stack/phdr/user_entry metadata).
- **Dependencies:** Mach/Hurd scalar types (`mach_port_t`, `vm_address_t`, etc.).
- **Integration role:** Contract consumed by startup code and later users (e.g., fd/port reporting logic).
- **Risks:** Layout changes would break binary assumptions in startup stack framing.
- **Study notes:** Keep the documented memory layout comment aligned with actual producer/consumer logic.

### `sources/base-system/glibc/hurd/intern-fd.c`
- **Purpose:** Allocate a new fd and install an I/O port into it.
- **Important symbols/config:** `_hurd_intern_fd(io_t port, int flags, int dealloc)`, `HURD_CRITICAL_BEGIN/END`.
- **Dependencies:** `_hurd_alloc_fd`, `_hurd_port2fd`, Mach deallocation.
- **Integration role:** Core helper behind user-facing `openport` and internal port-to-fd conversions.
- **Risks:** Failure path ownership (`dealloc`) must match caller expectations to avoid leaks/double-dealloc.
- **Study notes:** Verify lock ordering: descriptor lock is released after `_hurd_port2fd`.

### `sources/base-system/glibc/hurd/intr-msg.c`
- **Purpose:** Interruptible replacement for `mach_msg` used by Hurd RPC stubs.
- **Important symbols/config:** `_hurd_intr_rpc_mach_msg`, `INTR_MSG_TRAP`, `ss->intr_port`, `ss->cancel`, retry labels and EINTR/EIEIO handling.
- **Dependencies:** Mach message ABI, MIG reply conventions, Hurd signal-thread state (`struct hurd_sigstate`).
- **Integration role:** Enables signal-aware RPC interruption/restart semantics across libc RPC clients.
- **Risks:** Very high complexity in retry/cleanup; incorrect port-right cleanup or header restoration can leak rights or corrupt retries.
- **Study notes:** Focus on switch cases for `MACH_SEND_INTERRUPTED`, `MACH_RCV_INTERRUPTED`, `EINTR`, and pseudo-reply EINTR detection.

### `sources/base-system/glibc/hurd/intr-rpc.defs`
- **Purpose:** MiG defs hook to force interruptible stubs to import custom header.
- **Important symbols/config:** `#define INTR_INTERFACE uimport "intr-rpc.h";`
- **Dependencies:** MiG codegen preprocessor conventions.
- **Integration role:** Build-time glue so generated stubs call `_hurd_intr_rpc_mach_msg`.
- **Risks:** Mis-generation if MiG include conventions change.
- **Study notes:** Small file, but critical for wiring behavior globally.

### `sources/base-system/glibc/hurd/intr-rpc.h`
- **Purpose:** Header shim redefining `__mach_msg` for interruptible stubs.
- **Important symbols/config:** `#define __mach_msg _hurd_intr_rpc_mach_msg`.
- **Dependencies:** `hurd/signal.h` declarations.
- **Integration role:** Compile-time redirection used by MiG-generated user stubs.
- **Risks:** Macro substitution can have surprising scope effects if included outside intended stubs.
- **Study notes:** Confirm include boundaries in generated code paths.

### `sources/base-system/glibc/hurd/longjmp-ts.c`
- **Purpose:** Intended machine-state longjmp builder for thread state objects.
- **Important symbols/config:** `_hurd_longjmp_thread_state`, hard `#error` placeholder.
- **Dependencies:** `jmp_buf`, machine `thread_state` ABI.
- **Integration role:** Required by signal-unwind/trampoline logic for robust cross-stack longjmp restoration.
- **Risks:** Currently stubbed; unsupported arch path will fail build/use.
- **Study notes:** Architecture-specific implementation expected in `sysdeps/mach/hurd/MACHINE/`.

### `sources/base-system/glibc/hurd/lookup-at.c`
- **Purpose:** Hurd backend helper for `*at` path lookups and split operations.
- **Important symbols/config:** `__file_name_lookup_at`, `__file_name_split_at`, `__directory_name_split_at`, `AT_EMPTY_PATH`, `O_TMPFILE`.
- **Dependencies:** Hurd lookup stack (`__hurd_file_name_lookup`, retry helper), fd port macros (`HURD_DPORT_USE`).
- **Integration role:** Implements relative-to-fd semantics for higher-level POSIX `*at` APIs.
- **Risks:** Nested function wrapper replacing `INIT_PORT_CWDIR` is subtle; O_TMPFILE two-step logic must preserve rights/errors.
- **Study notes:** Compare absolute/AT_FDCWD fast path vs relative-fd wrapper path.

### `sources/base-system/glibc/hurd/lookup-retry.c`
- **Purpose:** Central retry engine for Hurd translator-aware pathname resolution.
- **Important symbols/config:** `__hurd_file_name_lookup_retry`, `retry_type` cases (`NORMAL`, `REAUTH`, `MAGICAL`), `MIN_ELOOP_THRESHOLD`.
- **Dependencies:** dir/file/auth/proc/term RPCs, `_hurd_ports_use`, optional fd table getter, translator metadata.
- **Integration role:** Core logic behind `hurd_file_name_lookup`; handles symlink-like translators, `/dev/fd`, `/dev/tty`, `/machtype`, `/pid`.
- **Risks:** Large state machine with complex port ref accounting and security checks (`O_NOFOLLOW` translator policy).
- **Study notes:** Track lifecycle of `*result`/`lastdir`; review magic-name branches and loop limit behavior.

### `sources/base-system/glibc/hurd/msgportdemux.c`
- **Purpose:** Signal-thread Mach server loop and demux for msg/exc protocols.
- **Important symbols/config:** `_hurd_msgport_receive`, `msgport_server`, `_hurd_msgport_thread`.
- **Dependencies:** `_S_msg_server`, `_S_exc_server`, `__mach_msg_server`.
- **Integration role:** Runtime service thread for signal/exception message handling.
- **Risks:** Infinite loop server path; any demux bug impacts signal delivery and interruptible RPC protocol.
- **Study notes:** Note early caching of self sigstate/thread to avoid lock deadlocks.

### `sources/base-system/glibc/hurd/new-fd.c`
- **Purpose:** Allocate/init `struct hurd_fd`.
- **Important symbols/config:** `_hurd_new_fd`, `_hurd_port_init`, `flags=0`.
- **Dependencies:** allocator and port-cell init helpers.
- **Integration role:** Primitive constructor used by fd table management.
- **Risks:** Allocation failure propagation only; caller must handle ownership.
- **Study notes:** Minimal utility; pair with fd free path for lifecycle understanding.

### `sources/base-system/glibc/hurd/openport.c`
- **Purpose:** Public wrapper to intern a port as fd without deallocating on failure.
- **Important symbols/config:** `openport`, `_hurd_intern_fd(..., dealloc=0)`.
- **Dependencies:** intern-fd helper.
- **Integration role:** User-facing API bridge.
- **Risks:** Caller retains cleanup responsibility on errors.
- **Study notes:** Semantics differ from internal callers that pass `dealloc=1`.

### `sources/base-system/glibc/hurd/path-lookup.c`
- **Purpose:** Path-search lookup (PATH-like colon list) helper and wrapper.
- **Important symbols/config:** `file_name_path_scan`, `__hurd_file_name_path_lookup`, `file_name_path_lookup`.
- **Dependencies:** string ops, core Hurd lookup entrypoint.
- **Integration role:** Implements executable/config-style path probing over Hurd lookup.
- **Risks:** VLA stack buffer sized by path component + filename; very long components can stress stack.
- **Study notes:** Error policy preserves first non-`ENOENT` while continuing search.

### `sources/base-system/glibc/hurd/pid2task.c`
- **Purpose:** Convert pid to Mach task port via proc server.
- **Important symbols/config:** `__pid2task`, weak alias `pid2task`.
- **Dependencies:** `__proc_pid2task`, `__USEPORT(PROC, ...)`.
- **Integration role:** Process/task identity bridge for Hurd APIs.
- **Risks:** Proc port availability/permissions can fail; returns `MACH_PORT_NULL` on error.
- **Study notes:** Symmetric counterpart is `task2pid.c`.

### `sources/base-system/glibc/hurd/port-cleanup.c`
- **Purpose:** Cleanup callbacks for longjmp/cancel unwinding of port usage.
- **Important symbols/config:** `_hurd_port_cleanup`, `_hurd_port_use_cleanup`.
- **Dependencies:** Mach dealloc, `_hurd_port_free`, jmp unwind contract.
- **Integration role:** Prevents leaked rights when control flow unwinds across resource users.
- **Risks:** Cleanup must match exact ownership semantics from userlink chain.
- **Study notes:** Read alongside sigunwind and port-use macros.

### `sources/base-system/glibc/hurd/port2fd.c`
- **Purpose:** Install I/O port into locked fd cell; handle controlling-tty association.
- **Important symbols/config:** `_hurd_port2fd`, `O_IGNORE_CTTY`, `O_CLOEXEC`, `_hurd_userlink_clear`.
- **Dependencies:** term RPCs (`__term_getctty`, `__term_open_ctty`), global pid/pgrp state.
- **Integration role:** Core fd materialization step after open/lookup/intern operations.
- **Risks:** CTTY detection path is nuanced; incorrect right replacement leaks old port refs.
- **Study notes:** Descriptor lock precondition is important for callers.

### `sources/base-system/glibc/hurd/ports-get.c`
- **Purpose:** Get init ports with optional custom getters.
- **Important symbols/config:** `_hurd_ports_getters[]`, `_hurd_ports_get`, `INIT_PORT_BOOTSTRAP`.
- **Dependencies:** task special port syscall, shared `_hurd_ports` cell array.
- **Integration role:** Generic retrieval used by `__USEPORT` ecosystem.
- **Risks:** Mixed getter/cached-port behavior; refcount increment errors would be severe.
- **Study notes:** Watch bounds checks against `_hurd_nports` and `INIT_PORT_MAX`.

### `sources/base-system/glibc/hurd/ports-set.c`
- **Purpose:** Set init ports with setter hooks and refcount acquisition.
- **Important symbols/config:** `_hurd_ports_setters[]`, `_hurd_ports_set`, specific setters for AUTH/PROC/CTTYID/BOOTSTRAP.
- **Dependencies:** Mach `mod_refs`, `_hurd_port_set`, specialized setter routines.
- **Integration role:** Central mutation point for process-global service ports.
- **Risks:** Takes +1 send right before setter call; setter failures may imply ownership subtleties.
- **Study notes:** Compare with get path to understand cache vs live special-port updates.

### `sources/base-system/glibc/hurd/preempt-sig.c`
- **Purpose:** Manage signal preemptor registration list and aggregate mask.
- **Important symbols/config:** `hurd_preempt_signals`, `hurd_unpreempt_signals`, `_hurdsig_preemptors`, `_hurdsig_preempted_set`.
- **Dependencies:** global signal lock.
- **Integration role:** Lets subsystems temporarily preempt handling of selected signals.
- **Risks:** List removal asserts on missing entry; misuse can crash in debug/assert builds.
- **Study notes:** Recompute mask only when needed to avoid stale preemption bits.

### `sources/base-system/glibc/hurd/privports.c`
- **Purpose:** Fetch and cache privileged host/device ports.
- **Important symbols/config:** `_hurd_host_priv`, `_hurd_device_master`, `__get_privileged_ports`.
- **Dependencies:** proc RPC `__proc_getprivports`, `_hurd_ports` initialization state.
- **Integration role:** Privilege bootstrap for callers needing host/device master rights.
- **Risks:** Failure when proc port unavailable; cached globals imply process-wide trust boundary.
- **Study notes:** Returns extra send rights to callers via `mod_refs`.

### `sources/base-system/glibc/hurd/report-wait.c`
- **Purpose:** Diagnostic RPC handlers describing thread wait state and port names.
- **Important symbols/config:** `_S_msg_report_wait`, `_S_msg_describe_ports`, helpers `describe_port/number`.
- **Dependencies:** thread state inspection macros (`SYSCALL_EXAMINE`, `MSG_EXAMINE`), sigstate lists, fd/init tables.
- **Integration role:** Introspection/debug support via msg server interface.
- **Risks:** Architecture-dependent thread-state decoding; brittle assumptions about syscall/msg layout.
- **Study notes:** `[]` around port indicates interruptible RPC (`ss->intr_port` match).

### `sources/base-system/glibc/hurd/set-hooks.h`
- **Purpose:** Symbol-set based hook declaration/definition/execution macros.
- **Important symbols/config:** `DEFINE_HOOK`, `RUN_HOOK`, `SET_RELHOOK`, fallback no-op macros.
- **Dependencies:** linker symbol set support via `libc-symbols.h`, arch hook helpers.
- **Integration role:** Lightweight plugin mechanism inside libc/Hurd (e.g., reauth hook chain).
- **Risks:** Behavior differs if symbol-set support absent; macro-heavy API can hide type mistakes.
- **Study notes:** Understand relative hook variant (`RUN_RELHOOK`) for relocation-optimized builds.

### `sources/base-system/glibc/hurd/set-host.c`
- **Purpose:** Atomically set host config item by writing new file then linking.
- **Important symbols/config:** `_hurd_set_host_config`, `__dir_mkfile`, `__io_write`, `__dir_link`.
- **Dependencies:** Hurd file/dir RPCs, split helper for parent/name.
- **Integration role:** Configuration writer used by host-setting utilities.
- **Risks:** Partial write handling relies on RPC return + `nwrote`; no explicit fsync durability semantics.
- **Study notes:** Pattern is “create temp node + link over name” for atomic replacement.

### `sources/base-system/glibc/hurd/setauth.c`
- **Purpose:** Replace auth port and reauthenticate libc-held resources.
- **Important symbols/config:** `_hurd_setauth`, `__setauth`, `_hurd_reauth_hook`, `reauth_lock`.
- **Dependencies:** auth/io reauth RPCs, port cells, id cache lock, hook framework.
- **Integration role:** Core identity-transition primitive used by uid/gid-changing APIs.
- **Risks:** Global mutation under concurrency; missed reauth path can leave stale credentials on ports.
- **Study notes:** Startup dtable special-case vs dynamic dtable via hook is key design split.

### `sources/base-system/glibc/hurd/seteuids.c`
- **Purpose:** Build auth object with new effective UID set, then apply via `setauth`.
- **Important symbols/config:** `seteuids`, retry on `EINTR`, stack VLA `gid_t new[n]`.
- **Dependencies:** `_hurd_check_ids`, `__auth_makeauth`, `__setauth`.
- **Integration role:** User-visible credential-change API built on auth port replacement.
- **Risks:** Type usage (`gid_t new` for uid input) is notable and worth verifying as intentional ABI reuse.
- **Study notes:** Critical section is only around ID snapshot and makeauth RPC, then global reauth step follows.

### `sources/base-system/glibc/hurd/siginfo.c`
- **Purpose:** Placeholder SIGINFO handler.
- **Important symbols/config:** `_hurd_siginfo_handler` prints fixed message.
- **Dependencies:** stdio internal `_IO_puts`.
- **Integration role:** Stub diagnostics; not full-featured signal reporting.
- **Risks:** Async-signal-safety concerns (`_IO_puts` is not generally signal-safe).
- **Study notes:** Marked `XXX`; likely unfinished.

### `sources/base-system/glibc/hurd/sigunwind.c`
- **Purpose:** Cleanup routine for `longjmp` unwinding across signal handlers, including altstack cases.
- **Important symbols/config:** `_hurdsig_longjmp_from_handler`, `cleanup` inline, `_hurd_longjmp_thread_state`, `__sigreturn`.
- **Dependencies:** sigstate locks/resource chains, jmpbuf unwind checks, pointer mangling, machine thread state ABI.
- **Integration role:** Critical correctness path for exceptions/longjmp with signal interruption.
- **Risks:** Highly delicate lock/signal-mask/state choreography; depends on arch-specific `longjmp-ts` implementation.
- **Study notes:** Distinguish fast path (normal unwind) vs altstack-off unwind requiring synthetic sigreturn.

### `sources/base-system/glibc/hurd/stack_chk_fail_local.c`
- **Purpose:** Hurd-side include wrapper for shared stack protector fail-local implementation.
- **Important symbols/config:** Includes `debug/stack_chk_fail_local.c`.
- **Dependencies:** shared glibc debug object.
- **Integration role:** Ensures target gets expected local stack-check fail symbol.
- **Risks:** Mostly build/link wiring risk if include path changes.
- **Study notes:** No local logic.

### `sources/base-system/glibc/hurd/task2pid.c`
- **Purpose:** Convert task port to pid via proc server.
- **Important symbols/config:** `__task2pid`, weak alias `task2pid`.
- **Dependencies:** `__proc_task2pid`.
- **Integration role:** Reverse mapping counterpart to `pid2task`.
- **Risks:** Permission/failure mapping through `__hurd_fail`.
- **Study notes:** Simple wrapper; useful in diagnostics/tooling.

### `sources/base-system/glibc/hurd/test-sig-rpc-interrupted.c`
- **Purpose:** Regression test for CPU-state save/restore across interrupted-and-restarted interruptible RPCs.
- **Important symbols/config:** signal handler mutates MMX/XMM state; helper threads `signal_sender`/`fake_interruptor`; validates retried message payload identity.
- **Dependencies:** Mach messaging, Hurd IO RPC (`io_read`), test support (`TEST_COMPARE`, `xpthread_*`), `test-xstate.h`.
- **Integration role:** Guards subtle interaction between signal delivery and `_hurd_intr_rpc_mach_msg` restart logic.
- **Risks:** Timing-sensitive concurrency test; architecture-dependent xstate helpers.
- **Study notes:** `SA_RESTART` plus explicit EINTR reply sequence is central to test scenario.

### `sources/base-system/glibc/hurd/test-sig-xstate.c`
- **Purpose:** Test that signal handling preserves/restores caller MMX/XMM state (single and double signal).
- **Important symbols/config:** atomics `startflag/loopflag`, `doublesig`, state set/get macros.
- **Dependencies:** pthread/signal, test infra, `test-xstate.h`.
- **Integration role:** Validates machine-context signal trampoline/save-restore correctness.
- **Risks:** Busy-wait loops and timing assumptions; only meaningful on x86 where helpers are enabled.
- **Study notes:** Double-signal path stresses nested signal context handling.

### `sources/base-system/glibc/hurd/test-xstate.h`
- **Purpose:** Architecture-gated MMX/XMM test helpers.
- **Important symbols/config:** `XSTATE_HELPERS_SUPPORTED`, buffer sizes, inline asm `SET_*`/`GET_*`.
- **Dependencies:** x86 register syntax/availability.
- **Integration role:** Shared utility for xstate signal tests.
- **Risks:** Non-x86 fallback disables most coverage (`XSTATE_HELPERS_SUPPORTED=0`).
- **Study notes:** Minimal state vectors (mm0/xmm0 only), so coverage is targeted not exhaustive.

### `sources/base-system/glibc/hurd/thread-cancel.c`
- **Purpose:** Implement cross-thread cancellation flagging and RPC interruption; self-check helper.
- **Important symbols/config:** `hurd_thread_cancel`, `hurd_check_cancel`, `ss->cancel`, `_hurdsig_abort_rpcs`, `cancel_hook`.
- **Dependencies:** sigstate lookup/locks, thread suspend/resume/state set APIs.
- **Integration role:** Cancellation foundation used by Hurd threading and RPC cancellation points.
- **Risks:** Suspend/lock/state-change race sensitivity; correctness depends on strict lock protocol.
- **Study notes:** Self-cancel fast path intentionally defers action until next cancellation point.

### `sources/base-system/glibc/hurd/thread-self.c`
- **Purpose:** Cheap current-thread retrieval from cached sigstate.
- **Important symbols/config:** `__hurd_thread_self`, weak alias `hurd_thread_self`.
- **Dependencies:** `_hurd_self_sigstate`.
- **Integration role:** Avoids syscall for thread identity in hot paths.
- **Risks:** Relies on sigstate TLS/cache integrity.
- **Study notes:** Tiny but performance-relevant utility.

### `sources/base-system/glibc/hurd/trampoline.c`
- **Purpose:** Intended architecture-specific signal-handler trampoline setup.
- **Important symbols/config:** `_hurd_setup_sighandler`, hard `#error` placeholder.
- **Dependencies:** `struct machine_thread_all_state`, sigaction/sigcontext ABI.
- **Integration role:** Core of signal delivery context construction.
- **Risks:** Stubbed here; actual support must come from machine sysdeps, otherwise incomplete build/behavior.
- **Study notes:** Pair with `sigunwind.c` and tests to understand required semantics.

### `sources/base-system/glibc/hurd/vpprintf.c`
- **Purpose:** `vprintf`-style formatter writing to Mach I/O port.
- **Important symbols/config:** `vpprintf`, cookie writer `do_write`, `_IO_cookie_init`.
- **Dependencies:** Hurd `__io_write`, glibc libio internals.
- **Integration role:** Convenience formatted output path for port-backed streams.
- **Risks:** Uses internal libio APIs; ABI/internal changes can break.
- **Study notes:** `do_write` ignores short-write count and returns `n` on success path.

### `sources/base-system/glibc/hurd/xattr.c`
- **Purpose:** Implement Hurd xattr operations for limited `gnu.*` namespace.
- **Important symbols/config:** `_hurd_xattr_get/set/remove/list`; supported attrs `gnu.author`, `gnu.translator`; `XATTR_CREATE/REPLACE`.
- **Dependencies:** `__io_stat`, translator RPCs (`__file_get_translator`, `__file_set_translator`), `munmap`.
- **Integration role:** Backend for POSIX-like xattr APIs on Hurd with translator/author semantics.
- **Risks:** Non-generic behavior (fixed attrs only); careful size/ERANGE semantics and mapped-buffer ownership are required.
- **Study notes:** `list` reports only attrs currently meaningful on node state (author differs, translator present).

