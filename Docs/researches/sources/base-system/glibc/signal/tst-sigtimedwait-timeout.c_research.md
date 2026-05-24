# Research: sources/base-system/glibc/signal/tst-sigtimedwait-timeout.c

Source group: `group-002579-7c7bc5c5378b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/signal/Makefile`
- **Purpose:** Build/test manifest for glibc `signal` subdir.
- **Important symbols/config:** `headers`, `routines`, and `tests` lists define installed API headers, compiled objects, and test executables.
- **Dependencies:** Includes `../Makeconfig` and `../Rules`; uses per-file `CFLAGS-*` and test `LDFLAGS-*`.
- **Integration role:** Central wiring point that decides which signal APIs are built from generic sources vs overridden by sysdeps.
- **Risks/study notes:** Many routines here are generic stubs; real behavior often comes from arch/OS overrides. `-Wl,-z,now` on `tst-minsigstksz-*` intentionally removes lazy binding stack noise.

### `sources/base-system/glibc/signal/Versions`
- **Purpose:** ELF symbol version script for signal-related `libc` exports.
- **Important symbols/config:** Version nodes `GLIBC_2.0`, `2.1`, `2.1.3`, `2.2`, `2.21`, `GLIBC_PRIVATE`; includes public and internal entry points.
- **Dependencies:** Consumed by linker/versioning machinery.
- **Integration role:** Preserves ABI compatibility and controls symbol visibility/history.
- **Risks/study notes:** Changing symbol-to-version mapping is ABI-breaking; `GLIBC_PRIVATE` (`__libc_sigaction`) is internal and not stable for applications.

### `sources/base-system/glibc/signal/allocrtsig.c`
- **Purpose:** Generic runtime allocation helpers for real-time signals.
- **Important symbols/config:** `current_rtmin/current_rtmax`, `__libc_current_sigrtmin`, `__libc_current_sigrtmax`, `__libc_allocate_rtsig`, `RESERVED_SIGRT`.
- **Dependencies:** `__SIGRTMIN/__SIGRTMAX` and `internal-signals.h`.
- **Integration role:** Backs `SIGRTMIN/SIGRTMAX` dynamic behavior and internal RT-signal consumers.
- **Risks/study notes:** No locking (assumes startup-time use); returns `-1` on unsupported platforms or exhaustion.

### `sources/base-system/glibc/signal/kill.c`
- **Purpose:** Generic fallback for `kill`.
- **Important symbols/config:** `__kill` sets `errno=ENOSYS`, `weak_alias(__kill, kill)`, `libc_hidden_def`.
- **Dependencies:** `errno.h`, `signal.h`, stub macros.
- **Integration role:** Placeholder when no sysdeps implementation exists.
- **Risks/study notes:** Functional only if overridden; otherwise all `kill` calls fail.

### `sources/base-system/glibc/signal/killpg.c`
- **Purpose:** Generic fallback for `killpg`.
- **Important symbols/config:** `killpg` returns `-1/ENOSYS`, `stub_warning(killpg)`.
- **Dependencies:** `errno.h`, `signal.h`.
- **Integration role:** Compatibility placeholder API.
- **Risks/study notes:** Requires platform override for usable process-group signaling.

### `sources/base-system/glibc/signal/libc_sigaction.c`
- **Purpose:** Internal low-level sigaction backend stub.
- **Important symbols/config:** `__libc_sigaction` returns `ENOSYS`; `libc_hidden_def`.
- **Dependencies:** `signal.h`, `errno.h`.
- **Integration role:** Called by higher-level `__sigaction`; expected to be replaced by sysdeps syscall wrapper.
- **Risks/study notes:** If not overridden, public `sigaction` path fails despite frontend validation.

### `sources/base-system/glibc/signal/raise.c`
- **Purpose:** Generic fallback for `raise`/`gsignal`.
- **Important symbols/config:** `raise` returns `ENOSYS`; `weak_alias(raise, gsignal)`.
- **Dependencies:** `signal.h`, `errno.h`.
- **Integration role:** API placeholder.
- **Risks/study notes:** Breaks all self-signal tests unless overridden.

### `sources/base-system/glibc/signal/sigaction.c`
- **Purpose:** Frontend validation/coordination wrapper for sigaction.
- **Important symbols/config:** `__sigaction`, rejects invalid/internal signals via `is_internal_signal`; special `SIGABRT` lock (`__abort_lock_wrlock/unlock`).
- **Dependencies:** `internal-signals.h`, `libc-lock.h`, `signal.h`.
- **Integration role:** Enforces policy and abort-safety around backend `__libc_sigaction`.
- **Risks/study notes:** Correctness depends on backend; internal-signal filtering is critical for libc internals.

### `sources/base-system/glibc/signal/sigaddset.c`
- **Purpose:** POSIX `sigaddset` implementation.
- **Important symbols/config:** Validates `set`, signal range, and internal-signal exclusion; calls `__sigaddset`.
- **Dependencies:** `sigsetops.h`, `internal-signals.h`.
- **Integration role:** Safe public wrapper around low-level bit ops.
- **Risks/study notes:** Internal signals cannot be added through public API by design.

### `sources/base-system/glibc/signal/sigaltstack.c`
- **Purpose:** Generic fallback for `sigaltstack`.
- **Important symbols/config:** Returns `ENOSYS`; `stub_warning(sigaltstack)`.
- **Dependencies:** `signal.h`, `errno.h`.
- **Integration role:** Placeholder for alternate-signal-stack API.
- **Risks/study notes:** Alt-stack tests depend on non-generic sysdeps implementation.

### `sources/base-system/glibc/signal/sigandset.c`
- **Purpose:** GNU extension `sigandset`.
- **Important symbols/config:** Null checks then `__sigandset`.
- **Dependencies:** `sigsetops.h`.
- **Integration role:** Utility set operation used in tests and user code.
- **Risks/study notes:** Simple wrapper; semantics rely on underlying sigset representation helpers.

### `sources/base-system/glibc/signal/sigblock.c`
- **Purpose:** Obsolete BSD `sigblock` fallback.
- **Important symbols/config:** `__sigblock` returns `ENOSYS`, weak alias to `sigblock`.
- **Dependencies:** `signal.h`, `errno.h`.
- **Integration role:** Legacy ABI endpoint.
- **Risks/study notes:** Deprecated int-mask API is inherently lossy on modern signal ranges.

### `sources/base-system/glibc/signal/sigdelset.c`
- **Purpose:** POSIX `sigdelset` implementation.
- **Important symbols/config:** Validates inputs and excludes internal signals; calls `__sigdelset`.
- **Dependencies:** `sigsetops.h`, `internal-signals.h`.
- **Integration role:** Public checked wrapper.
- **Risks/study notes:** Same internal-signal policy constraints as `sigaddset`.

### `sources/base-system/glibc/signal/sigempty.c`
- **Purpose:** POSIX `sigemptyset`.
- **Important symbols/config:** Null check; calls `__sigemptyset`.
- **Dependencies:** `sigsetops.h`.
- **Integration role:** Core set initializer used widely across signal APIs/tests.
- **Risks/study notes:** Straightforward; failure mode only invalid pointer.

### `sources/base-system/glibc/signal/sigfillset.c`
- **Purpose:** POSIX `sigfillset` with libc-internal filtering.
- **Important symbols/config:** `__sigfillset` then `clear_internal_signals`.
- **Dependencies:** `internal-signals.h`, `sigsetops.h`.
- **Integration role:** Prevents callers from blocking/reserving libc private signals.
- **Risks/study notes:** Important semantic nuance: “all signals” excludes libc internals.

### `sources/base-system/glibc/signal/siggetmask.c`
- **Purpose:** Legacy alias for `sigblock(0)`.
- **Important symbols/config:** `siggetmask` calls `__sigblock(0)`; emits `link_warning` deprecation.
- **Dependencies:** `signal.h`.
- **Integration role:** Backward compatibility only.
- **Risks/study notes:** Deprecated and tied to old int-mask model.

### `sources/base-system/glibc/signal/sighold.c`
- **Purpose:** Deprecated X/Open helper to block one signal.
- **Important symbols/config:** Builds single-signal set with `sigemptyset/sigaddset`; calls `__sigprocmask(SIG_BLOCK,...)`.
- **Dependencies:** `signal.h`, `stddef.h`.
- **Integration role:** Thin convenience wrapper over modern mask API.
- **Risks/study notes:** Behavior inherits `sigaddset` validation and `__sigprocmask` backend availability.

### `sources/base-system/glibc/signal/sigignore.c`
- **Purpose:** Deprecated API fallback to set disposition `SIG_IGN`.
- **Important symbols/config:** Stub returns `ENOSYS`.
- **Dependencies:** `signal.h`, `errno.h`.
- **Integration role:** Legacy endpoint.
- **Risks/study notes:** Needs override; tests expecting working deprecated APIs would fail on pure generic build.

### `sources/base-system/glibc/signal/sigintr.c`
- **Purpose:** Deprecated `siginterrupt` fallback.
- **Important symbols/config:** Stub returns `ENOSYS`.
- **Dependencies:** `signal.h`, `errno.h`.
- **Integration role:** Legacy compatibility API.
- **Risks/study notes:** Modern guidance is `sigaction` + `SA_RESTART`; generic file intentionally nonfunctional.

### `sources/base-system/glibc/signal/sigisempty.c`
- **Purpose:** GNU extension `sigisemptyset`.
- **Important symbols/config:** Null check; calls `__sigisemptyset`.
- **Dependencies:** `sigsetops.h`.
- **Integration role:** Utility for testing/logic on masks.
- **Risks/study notes:** Returns `-1/EINVAL` on null unlike macro-like helpers.

### `sources/base-system/glibc/signal/sigismem.c`
- **Purpose:** POSIX `sigismember`.
- **Important symbols/config:** Validates range `1..NSIG-1`; calls `__sigismember`.
- **Dependencies:** `sigsetops.h`.
- **Integration role:** Core query primitive for masks.
- **Risks/study notes:** Unlike add/del wrappers, does not reject internal signals explicitly.

### `sources/base-system/glibc/signal/signal.c`
- **Purpose:** Generic fallback for BSD-semantic `signal` and alias `ssignal`.
- **Important symbols/config:** Returns `SIG_ERR` with `ENOSYS`; weak alias.
- **Dependencies:** `signal.h`, `errno.h`.
- **Integration role:** Placeholder API.
- **Risks/study notes:** Must be overridden to support basic handler installation.

### `sources/base-system/glibc/signal/signal.h`
- **Purpose:** Primary public signal API header for glibc.
- **Important symbols/config:** Feature-test gated declarations (`__USE_*`), `__sighandler_t`, `signal/sysv_signal/bsd_signal`, mask APIs, `sigaction` suite, RT APIs, deprecated compatibility APIs, `SIGRTMIN/SIGRTMAX` macros via functions.
- **Dependencies:** Many `bits/*` type/constant headers, feature machinery in `<features.h>`.
- **Integration role:** Contracts API/ABI surface and conditional namespace exposure.
- **Risks/study notes:** Semantics vary by feature macros; deprecated APIs remain for compatibility; time64 redirection for `sigtimedwait` is an ABI detail to track.

### `sources/base-system/glibc/signal/sigorset.c`
- **Purpose:** GNU extension `sigorset`.
- **Important symbols/config:** Null checks; calls `__sigorset`.
- **Dependencies:** `sigsetops.h`.
- **Integration role:** Convenience set-combine helper.
- **Risks/study notes:** Minimal wrapper; correctness delegated to bit-ops backend.

### `sources/base-system/glibc/signal/sigpause.c`
- **Purpose:** Compatibility implementation scaffold for old BSD and XPG `sigpause` variants.
- **Important symbols/config:** `__sigpause`, `__default_sigpause` weak alias `sigpause`, weak `__xpg___sigpause`; all stubs.
- **Dependencies:** symbol-renaming dance around `sigpause` macro/name.
- **Integration role:** Maintains multiple historical entry points/signatures.
- **Risks/study notes:** High ABI complexity despite stub body; easy place for symbol/semantic mismatches if altered.

### `sources/base-system/glibc/signal/sigpending.c`
- **Purpose:** Generic fallback for `sigpending`.
- **Important symbols/config:** Validates non-null `set`, then `ENOSYS`.
- **Dependencies:** `signal.h`, `errno.h`.
- **Integration role:** Placeholder pending-signal query.
- **Risks/study notes:** Frontend validates pointer only; actual syscall behavior absent in generic build.

### `sources/base-system/glibc/signal/sigprocmask.c`
- **Purpose:** Generic fallback for mask-changing API with argument validation.
- **Important symbols/config:** `__sigprocmask` checks `how` in `{SIG_BLOCK,SIG_UNBLOCK,SIG_SETMASK}`, then `ENOSYS`; weak alias to `sigprocmask`.
- **Dependencies:** `signal.h`, `errno.h`.
- **Integration role:** Shared internal/public entry point; used by wrappers like `sighold/sigrelse`.
- **Risks/study notes:** No `stub_warning` intentionally (to avoid noise from `abort` internals); can hide platform-missing implementation until runtime.

### `sources/base-system/glibc/signal/sigqueue.c`
- **Purpose:** POSIX.1b `sigqueue` fallback.
- **Important symbols/config:** `__sigqueue` stub, weak alias `sigqueue`.
- **Dependencies:** `signal.h`, `sys/types.h`.
- **Integration role:** Real-time queued-signal API endpoint.
- **Risks/study notes:** Requires kernel/sysdeps support; generic build always fails.

### `sources/base-system/glibc/signal/sigrelse.c`
- **Purpose:** Deprecated X/Open helper to unblock one signal.
- **Important symbols/config:** Creates singleton set and calls `__sigprocmask(SIG_UNBLOCK,...)`.
- **Dependencies:** `sigemptyset`, `sigaddset`, `__sigprocmask`.
- **Integration role:** Convenience wrapper over modern mask API.
- **Risks/study notes:** Same backend dependency/failure profile as `sighold`.

### `sources/base-system/glibc/signal/sigreturn.c`
- **Purpose:** Legacy `sigreturn` fallback.
- **Important symbols/config:** `__sigreturn` stub, weak alias `sigreturn`.
- **Dependencies:** `signal.h`, `errno.h`.
- **Integration role:** Obsolete context-restore ABI.
- **Risks/study notes:** Highly platform-specific in real systems; generic stub only keeps symbol presence.

### `sources/base-system/glibc/signal/sigset.c`
- **Purpose:** Deprecated `sigset` fallback.
- **Important symbols/config:** Returns `-1` as `__sighandler_t` with `ENOSYS`; stub warning.
- **Dependencies:** `signal.h`, `errno.h`.
- **Integration role:** X/Open compatibility endpoint.
- **Risks/study notes:** Must preserve odd return/disposition semantics in non-stub implementations.

### `sources/base-system/glibc/signal/sigsetmask.c`
- **Purpose:** Obsolete BSD `sigsetmask` fallback.
- **Important symbols/config:** `__sigsetmask` stub; weak alias `sigsetmask`.
- **Dependencies:** `signal.h`, `errno.h`.
- **Integration role:** Legacy int-mask ABI.
- **Risks/study notes:** Deprecated and limited by int-width mask model.

### `sources/base-system/glibc/signal/sigsetops.c`
- **Purpose:** Out-of-line compatibility symbols for old inline sigset helpers.
- **Important symbols/config:** `__sigismember_compat`, `__sigaddset_compat`, `__sigdelset_compat`; gated by `SHLIB_COMPAT(libc, GLIBC_2_0, GLIBC_2_26)`.
- **Dependencies:** `sigsetops.h`, `shlib-compat.h`.
- **Integration role:** Ensures binaries expecting old symbol forms still link/run.
- **Risks/study notes:** Pure ABI glue; avoid altering signatures/version tags.

### `sources/base-system/glibc/signal/sigstack.c`
- **Purpose:** Legacy `sigstack` fallback.
- **Important symbols/config:** Stub returns `ENOSYS`.
- **Dependencies:** `signal.h`, `errno.h`.
- **Integration role:** Deprecated alternate-stack API compatibility.
- **Risks/study notes:** Obsolete interface; modern code should use `sigaltstack`.

### `sources/base-system/glibc/signal/sigsuspend.c`
- **Purpose:** Generic fallback for `sigsuspend`.
- **Important symbols/config:** `__sigsuspend` stub; weak alias `sigsuspend`; hidden def.
- **Dependencies:** `signal.h`, `errno.h`.
- **Integration role:** Cancellation-point API endpoint.
- **Risks/study notes:** Stub warnings emitted for both symbol names; runtime failure without sysdeps.

### `sources/base-system/glibc/signal/sigtimedwait.c`
- **Purpose:** Generic fallback for POSIX `sigtimedwait`.
- **Important symbols/config:** `__sigtimedwait` stub; weak alias `sigtimedwait`; hidden def.
- **Dependencies:** `signal.h`, `errno.h`.
- **Integration role:** Timed pending-signal wait endpoint.
- **Risks/study notes:** Timeout/error behavior in tests requires real implementation, not this stub.

### `sources/base-system/glibc/signal/sigvec.c`
- **Purpose:** 4.2BSD `sigvec` ABI-compat implementation.
- **Important symbols/config:** Internal `struct sigvec`, `SV_*` flags, conversion helpers `sigset-cvt-mask.h`, compatibility export `compat_symbol(..., sigvec, GLIBC_2_0)`.
- **Dependencies:** `__sigaction`, `shlib-compat.h`, optional `SA_RESETHAND/SA_ONSTACK/SA_RESTART`.
- **Integration role:** Translates obsolete sigvec semantics to `sigaction`.
- **Risks/study notes:** Complex conditional fallback when `SA_RESETHAND` absent uses wrapper state and has FIXME comments; subtle behavioral edge cases likely.

### `sources/base-system/glibc/signal/sigwait.c`
- **Purpose:** Generic fallback for POSIX `sigwait`.
- **Important symbols/config:** `__sigwait` stub; weak alias `sigwait`.
- **Dependencies:** `signal.h`, `errno.h`.
- **Integration role:** Threaded signal wait API endpoint.
- **Risks/study notes:** Real semantics require robust restart/EINTR handling; generic file does none.

### `sources/base-system/glibc/signal/sigwaitinfo.c`
- **Purpose:** Generic fallback for POSIX `sigwaitinfo`.
- **Important symbols/config:** `__sigwaitinfo` stub; hidden def + weak alias.
- **Dependencies:** `signal.h`, `errno.h`.
- **Integration role:** Info-returning wait API endpoint.
- **Risks/study notes:** Nonfunctional without sysdeps override.

### `sources/base-system/glibc/signal/sysv_signal.c`
- **Purpose:** SysV semantic `signal` entry-point fallback.
- **Important symbols/config:** Validates `handler != SIG_ERR` and signal range, then `ENOSYS`; weak alias `sysv_signal`.
- **Dependencies:** `signal.h`, `errno.h`.
- **Integration role:** Used by header redirection in non-`__USE_MISC` modes.
- **Risks/study notes:** Frontend checks are present, but core behavior absent in generic form.

### `sources/base-system/glibc/signal/tst-minsigstksz-1.c`
- **Purpose:** Verify non-terminating async-signal-safe operations on `MINSIGSTKSZ` alt stack.
- **Important symbols/config:** Handlers mutate `volatile sig_atomic_t`, optional lock-free atomic increment, in-handler `signal(sig,SIG_IGN)` case.
- **Dependencies:** `support/xsignal.h`, `support/check.h`, `sigaction`, `raise`.
- **Integration role:** Regression/safety test for minimum alternate stack behavior.
- **Risks/study notes:** Conditional atomic coverage (`ATOMIC_INT_LOCK_FREE==2`); intentionally avoids unsafe reporting inside handler.

### `sources/base-system/glibc/signal/tst-minsigstksz-2.c`
- **Purpose:** Validate `abort()` from alt-stack signal handler.
- **Important symbols/config:** Handler calls `abort`; expects process death by `SIGABRT`.
- **Dependencies:** support test driver with `EXPECTED_SIGNAL`.
- **Integration role:** Ensures termination path works under minimal alt stack.
- **Risks/study notes:** Explicitly avoids nested `SIGABRT` handler due to stack-size limits.

### `sources/base-system/glibc/signal/tst-minsigstksz-3.c`
- **Purpose:** Validate `_Exit` from alt-stack handler.
- **Important symbols/config:** `EXPECTED_STATUS 3`, handler calls `_Exit`.
- **Dependencies:** support test framework.
- **Integration role:** Checks async-safe immediate-exit path on alt stack.
- **Risks/study notes:** Any return from handler indicates failure.

### `sources/base-system/glibc/signal/tst-minsigstksz-3a.c`
- **Purpose:** Same as previous but for POSIX `_exit`.
- **Important symbols/config:** `EXPECTED_STATUS 3`, handler `_exit`.
- **Dependencies:** `<unistd.h>`, support framework.
- **Integration role:** Confirms `_Exit`/`_exit` interchangeability in this context.
- **Risks/study notes:** Behavioral parity expected; test guards that assumption.

### `sources/base-system/glibc/signal/tst-minsigstksz-4.c`
- **Purpose:** Validate `quick_exit` from alt-stack handler.
- **Important symbols/config:** `EXPECTED_STATUS 3`, handler `quick_exit`.
- **Dependencies:** support framework.
- **Integration role:** Exercises quick-exit path under constrained signal stack.
- **Risks/study notes:** Comment notes safety assumption: no `at_quick_exit` callbacks.

### `sources/base-system/glibc/signal/tst-minsigstksz-5.c`
- **Purpose:** Ensure `sigaltstack` uses exactly configured `MINSIGSTKSZ` region.
- **Important symbols/config:** 64MB sentinel buffer (`0xCC`), alt-stack carved mid-buffer, handler touches local 256-byte stack array.
- **Dependencies:** `sigaltstack`, `sigaction(SA_ONSTACK)`, `kill/getpid`.
- **Integration role:** Memory-boundary integrity regression for alternate stack delivery.
- **Risks/study notes:** Detects writes below/above configured stack; sensitive to ABI/kernel stack setup correctness.

### `sources/base-system/glibc/signal/tst-raise.c`
- **Purpose:** Basic functional check: `raise(SIGUSR1)` triggers installed `sigaction` handler twice.
- **Important symbols/config:** Global `volatile int count`, handler increments.
- **Dependencies:** `sigaction`, `raise`, stdio/stdlib.
- **Integration role:** Sanity test for core raise/signal delivery path.
- **Risks/study notes:** Would immediately expose generic `raise` stub (`ENOSYS`).

### `sources/base-system/glibc/signal/tst-sigaction.c`
- **Purpose:** Regression test for BZ #23069 on retrieving installed sigaction state.
- **Important symbols/config:** Installs `my_sig_handler`, re-reads via `sigaction(SIGUSR1,NULL,&act)`, verifies flags/mask.
- **Dependencies:** `support/check.h`, `_NSIG`, `sigismember`.
- **Integration role:** Guards against mask/flag corruption in `sigaction` set/get.
- **Risks/study notes:** Iterates entire signal range to ensure empty mask fidelity.

### `sources/base-system/glibc/signal/tst-sigisemptyset.c`
- **Purpose:** Test GNU set helpers and mask/pending interactions.
- **Important symbols/config:** Exercises `sigisemptyset`, `sigorset`, `sigandset`, `sigprocmask`, `sigpending`, `sigaddset`.
- **Dependencies:** `support/check.h`.
- **Integration role:** Validates helper correctness across empty/full/blocked states.
- **Risks/study notes:** Includes loop up to `NSIG`; skips invalid/internal signals when `sigaddset` fails.

### `sources/base-system/glibc/signal/tst-signal.c`
- **Purpose:** Simple end-to-end `signal` + `raise` smoke test.
- **Important symbols/config:** Handler sets `win=1` and prints `strsignal`.
- **Dependencies:** `signal`, `raise`, stdio/stdlib/string.
- **Integration role:** User-facing behavior check for traditional signal API.
- **Risks/study notes:** Non-support style (prints) but effective quick regression.

### `sources/base-system/glibc/signal/tst-sigset.c`
- **Purpose:** Broad correctness test for `sigemptyset/sigaddset/sigdelset/sigismember`.
- **Important symbols/config:** `VERIFY` macro over many standard, historical, arch-specific, and RT signals.
- **Dependencies:** `support/check.h`, `SIGRTMIN..SIGRTMAX`.
- **Integration role:** Core validation of signal-set primitives across signal namespace.
- **Risks/study notes:** Real-time loop depends on runtime RT range functions and internal-signal filtering semantics.

### `sources/base-system/glibc/signal/tst-sigset2.c`
- **Purpose:** Regression test for `sigset(SIG_HOLD)` semantics (BZ #1951).
- **Important symbols/config:** Three forked subtests check returned previous disposition (`SIG_HOLD`/`SIG_DFL`) under different sequences.
- **Dependencies:** `sighold`, `sigset`, `sigprocmask`, `waitpid`, `xsignal`.
- **Integration role:** Protects deprecated API compatibility behavior.
- **Risks/study notes:** Verbose diagnostic style; relies on process isolation to avoid cross-test mask/disposition contamination.

### `sources/base-system/glibc/signal/tst-sigsimple.c`
- **Purpose:** Validate invalid-signal handling for deprecated `sighold/sigrelse`.
- **Important symbols/config:** Macro `RUN(test)` expects `-1` and `errno==EINVAL`.
- **Dependencies:** `libc-diag.h` (suppresses deprecation warnings), `test-skeleton`.
- **Integration role:** Ensures frontend validation rejects out-of-range signal numbers.
- **Risks/study notes:** Good sentinel for wrappers that compose `sigaddset` + `__sigprocmask`.

### `sources/base-system/glibc/signal/tst-sigtimedwait-timeout.c`
- **Purpose:** Regression that timed-out `sigtimedwait` does not break later signal delivery.
- **Important symbols/config:** Child sends two `SIGUSR1`; parent blocks signal, calls `sigtimedwait` with 0.5s timeout, then unblocks and verifies handler deliveries/EINTR.
- **Dependencies:** `support/check.h`, `xfork/xwaitpid`, `nanosleep`, `sigprocmask`, `signal`.
- **Integration role:** Exercises interaction between pending queues, timeout path, and async handler resumption.
- **Risks/study notes:** Timing-sensitive by design; uses 1s sleeps to reduce flakiness.

### `sources/base-system/glibc/signal/tst-sigwait-eintr.c`
- **Purpose:** Regression for bug 22478: `sigwait` should not fail with `EINTR`.
- **Important symbols/config:** Child sends `SIGUSR1` then `SIGUSR2`; parent blocks `SIGUSR2`, installs handler for `SIGUSR1`, waits with `sigwait` for `SIGUSR2`.
- **Dependencies:** `support/check.h`, `xfork/xwaitpid`, `signal`, `sigprocmask`.
- **Integration role:** Verifies robust wait semantics when unrelated handled signal arrives first.
- **Risks/study notes:** Distinguishes API contract (`sigwait` returns error code, not `-1/errno`) and asserts correct usage.

