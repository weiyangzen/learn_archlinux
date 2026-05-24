# Research: sources/security/libcap/psx/psx_churn_test.go

Source group: `group-026774-56d60e6d0e89`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/libcap/psx/License`
- **Purpose:** Defines dual-licensing for `libcap/psx` under either BSD-3-Clause or GPL-2.0-only.
- **Important symbols/configuration:** SPDX header explicitly says `BSD-3-Clause OR GPL-2.0-only`; redistribution terms differ by chosen license.
- **Dependencies:** Legal dependency for distribution/compliance, not runtime code.
- **Integration role:** Governs how this package can be consumed by downstream projects (permissive path via BSD, copyleft path via GPLv2).
- **Risks:** License-selection mistakes can create compliance violations (e.g., GPL obligations when redistributing binaries without source offer).
- **Study notes:** Track which license path your build/distribution uses and ensure notices are preserved in source and binary artifacts.

## FILE: `sources/security/libcap/psx/README.md`
- **Purpose:** High-level package intent: Linux Go API to mirror syscalls across all runtime threads for privilege-state consistency.
- **Important symbols/configuration:** Module import path `kernel.org/pub/linux/libs/security/libcap/psx`; behavior split by `CGO_ENABLED=0/1`; Go 1.16+ requirement for non-cgo path.
- **Dependencies:** Required by `kernel.org/pub/linux/libs/security/libcap/cap`; cgo path depends on C `libpsx`.
- **Integration role:** Documents why privilege-changing syscalls in Go need all-thread execution due to goroutine/thread migration.
- **Risks:** Using normal `syscall` for privilege mutation can leave thread-divergent security state.
- **Study notes:** Treat this as the architecture map; then read `doc.go`, `psx.go`, and `psx_cgo.go` for exact behavior.

## FILE: `sources/security/libcap/psx/doc.go`
- **Purpose:** Package-level behavioral spec for both cgo and non-cgo implementations.
- **Important symbols/configuration:** `CGO_ENABLED` mode switch; `syscall.AllThreadsSyscall*` in Go >=1.16; C `libpsx` synchronization path otherwise.
- **Dependencies:** References kernel bug `219478` and Fully Capable docs for rationale/history.
- **Integration role:** Explains semantic contract: first thread result is authoritative, then syscall is propagated to all threads.
- **Risks:** Pre-1.16 support is documented as fragile and potentially hang-prone.
- **Study notes:** Use this as source of truth for expected invariants before reviewing C internals.

## FILE: `sources/security/libcap/psx/go.mod`
- **Purpose:** Declares standalone Go module for `psx`.
- **Important symbols/configuration:** `module kernel.org/pub/linux/libs/security/libcap/psx`; `go 1.11`.
- **Dependencies:** Minimal module metadata only; code-level build tags enforce stronger runtime/toolchain constraints where needed.
- **Integration role:** Allows importing `psx` independently.
- **Risks:** `go 1.11` here may look inconsistent with features requiring 1.16+, so build tags must be respected.
- **Study notes:** Confirm CI matrix includes both cgo and non-cgo builds with appropriate Go versions.

## FILE: `sources/security/libcap/psx/libpsx.h`
- **Purpose:** Private internal header defining synchronization primitives and global tracker structures for PSX runtime coordination.
- **Important symbols/configuration:** `_psx_mu_lock/_psx_mu_unlock` atomics; `psx_tracker_state_t` (`_PSX_IDLE/_SETUP/_SYSCALL/_EXITING`); `psx_thread_ref_t`; global `psx_tracker`.
- **Dependencies:** Includes `<syscall.h>` and public `psx_syscall.h`; coupled to `psx.c` and `psx_calls.c`.
- **Integration role:** Shared internal contract between orchestration logic (`psx.c`) and signal/handler logic (`psx_calls.c`).
- **Risks:** Low-level lock and state handling are correctness-critical; subtle races or stale map entries can break thread coordination.
- **Study notes:** Track all `psx_tracker` field writers/readers across C files to validate lock discipline.

## FILE: `sources/security/libcap/psx/psx.c`
- **Purpose:** Core PSX engine that performs one syscall locally, then mirrors it to all process threads and enforces consistency policy.
- **Important symbols/configuration:** `psx_load_syscalls`, global `psx_tracker`, `__psx_syscall`, `psx_set_sensitivity`; signal number set to `33`; `/proc/<pid>/task` scanning via raw `getdents64`.
- **Dependencies:** Depends on `psx_calls.c` for signal handler installation/dispatch; uses raw Linux syscalls (`tkill`, `getdents64`, etc.).
- **Integration role:** Main implementation behind C API `psx_syscall3/6`; also provides weak-link override mechanism for other libs (e.g., libcap).
- **Risks:** Complex concurrency/state machine; uses `SIGKILL` on severe failures/mismatch (depending on sensitivity); architecture/runtime interactions can deadlock or terminate process if invariants fail.
- **Study notes:** Focus review on state transitions (`_IDLE -> _SETUP -> _SYSCALL -> _IDLE`), map resizing collision path, and mismatch handling path.

## FILE: `sources/security/libcap/psx/psx.go`
- **Purpose:** Non-cgo Go implementation wrapper for all-thread syscalls.
- **Important symbols/configuration:** Build tags `linux && !cgo && go1.16`; `Syscall3` -> `syscall.AllThreadsSyscall`; `Syscall6` -> `syscall.AllThreadsSyscall6`.
- **Dependencies:** Standard library `syscall`.
- **Integration role:** Keeps API stable across cgo/non-cgo while delegating behavior to Go runtime primitives.
- **Risks:** Limited to Go 1.16+ and Linux; behavior differences vs cgo path (panic semantics from stdlib path vs signal-kill behavior in C path) matter operationally.
- **Study notes:** Compare failure semantics with `psx_cgo.go` to avoid surprises in mixed build environments.

## FILE: `sources/security/libcap/psx/psx_calls.c`
- **Purpose:** Installs/maintains PSX signal interception and executes mirrored syscall in signal handler context.
- **Important symbols/configuration:** Architecture-conditional signal struct definitions; `_psx_rt_sigaction/_psx_rt_sigprocmask`; `psx_posix_syscall_actor`; `psx_confirm_sigaction`.
- **Dependencies:** Heavy dependence on kernel ABI details and `libpsx.h` tracker state.
- **Integration role:** Provides the “thread fanout” execution mechanism used by `psx.c` after initial syscall succeeds.
- **Risks:** Highly architecture-sensitive; manual sigaction ABI shims can break on header/kernel/libc mismatches; handler chaining correctness is delicate.
- **Study notes:** Prioritize auditing handler-compatibility logic (`chained_action`, `SA_RESTORER`, `SI_TKILL` checks) per target architecture.

## FILE: `sources/security/libcap/psx/psx_cgo.go`
- **Purpose:** Go cgo bridge to C `libpsx` syscalls with errno handling and strict mismatch policy.
- **Important symbols/configuration:** Build tag `linux && cgo`; `forceFatal()` uses `C.psx_set_sensitivity(C.PSX_ERROR)` once; `runtime.LockOSThread()` around syscall wrappers.
- **Dependencies:** cgo import of `psx_syscall.h`, C errno helper `__errno_too`, Go `runtime/sync/syscall`.
- **Integration role:** Ensures Go callers use C PSX mechanism and see correct errno behavior on the calling thread.
- **Risks:** Global sensitivity escalation to `PSX_ERROR` means mismatch can hard-kill process; thread locking is required for errno consistency.
- **Study notes:** Validate caller expectations about fatal behavior and thread pinning costs in high-frequency paths.

## FILE: `sources/security/libcap/psx/psx_cgo_test.go`
- **Purpose:** Verifies errno preservation/overwrite semantics for cgo-backed `Syscall3/6`.
- **Important symbols/configuration:** `TestErrno`; explicit `runtime.LockOSThread`; uses `SYS_GETUID` success and malformed call behavior assumptions.
- **Dependencies:** Relies on test-only `setErrno` helper in `psx_cgo.go`.
- **Integration role:** Guards contract that successful calls do not clobber existing errno, failing calls set errno appropriately.
- **Risks:** Platform/runtime differences in errno behavior could make test brittle if underlying assumptions change.
- **Study notes:** Keep this test enabled whenever touching errno paths or cgo thread-lock behavior.

## FILE: `sources/security/libcap/psx/psx_churn_test.go`
- **Purpose:** Regression test for thread churn + syscall interplay (Go issue 42494 class).
- **Important symbols/configuration:** `TestThreadChurn`; toggles `killAThread` activity and `Syscall3(SYS_PRCTL, PR_SET_KEEPCAPS, ...)`.
- **Dependencies:** Uses helper `killAThread` from `psx_test.go`; depends on Linux `prctl`.
- **Integration role:** Stress-checks stability under concurrent thread teardown and mirrored syscall execution.
- **Risks:** Concurrency tests can be timing-sensitive; failures may be intermittent and environment-dependent.
- **Study notes:** Useful canary after changes in signal handling, thread map tracking, or runtime interaction.

## FILE: `sources/security/libcap/psx/psx_syscall.h`
- **Purpose:** Public C API header for libpsx syscall mirroring.
- **Important symbols/configuration:** Version macros `LIBPSX_MAJOR 2`, `LIBPSX_MINOR 78`; macro `psx_syscall(...)` vararg-count trick; functions `psx_syscall3/6`, `psx_load_syscalls`, `psx_set_sensitivity`; enum `PSX_IGNORE/WARNING/ERROR`.
- **Dependencies:** Consumed by C/C++ callers and cgo bridge.
- **Integration role:** External contract and linkage guidance (`-lpsx -lpthread`, linker flags for libcap integration).
- **Risks:** Macro-based vararg dispatch is not function-pointer compatible; misuse in dynamic dispatch code can fail.
- **Study notes:** Treat this as ABI boundary; any signature/enum changes are compatibility-sensitive.

## FILE: `sources/security/libcap/psx/psx_test.go`
- **Purpose:** Core Go tests for syscall wrappers, thread-shared state behavior, and thread lifecycle helper.
- **Important symbols/configuration:** `TestSyscall3`, `TestSyscall6`, `TestShared`, `killAThread`; validates `getpid`, malformed `capget`, and `prctl` keepcaps mirroring.
- **Dependencies:** Uses Go runtime thread pinning and Linux syscall constants.
- **Integration role:** End-to-end behavioral verification across basic correctness and multi-thread state propagation.
- **Risks:** `TestShared` is concurrency-heavy and may mask rare races unless repeatedly run under stress/race tooling.
- **Study notes:** Pair with `psx_churn_test.go` for regression coverage when touching state machine or signal fanout logic.

