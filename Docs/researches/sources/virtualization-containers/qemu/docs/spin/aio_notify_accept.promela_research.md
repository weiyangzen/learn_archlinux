# Research: sources/virtualization-containers/qemu/docs/spin/aio_notify_accept.promela

Source group: `group-036175-c90281c18b44`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/docs/spin/aio_notify.promela`
- **Purpose**: Models `ctx->notify_me` vs `aio_notify()` interaction to check that request bits are eventually consumed without lost wakeups.
- **Important symbols/config**:
  - `MAX`, `LAST`, `FINAL`: define finite request-bit workload and completion target.
  - Shared state: `notify_me`, `event`, `req`, `done`.
  - `BUG` guard: removes `req > 0` short-circuit in `waiter`, forcing a problematic wait path.
  - `never` claim: enforces `[] done < FINAL` negation (i.e., verify eventual completion to `FINAL`).
- **Dependencies**: SPIN/Promela semantics (`atomic`, `never`, nondeterministic `if/do`), no external code linkage.
- **Integration role**: Minimal proof artifact for aio wakeup logic; documents why `notify_me` gating is safe when implemented correctly.
- **Risks**:
  - Model is intentionally small/abstract; may miss memory-ordering or multi-waiter real-world effects.
  - `notify_me == 1` assumes single waiter-state meaning; fragile if real implementation diverges.
- **Study notes**:
  - Trace the handshake: notifier sets `req` bit, maybe sets `event`, waiter drains `req` atomically into `done`.
  - Compare verification with/without `-DBUG` to see the exact liveness regression.

### `sources/virtualization-containers/qemu/docs/spin/aio_notify_accept.promela`
- **Purpose**: Models interaction between `ctx->notified` and `ctx->notifier`, including two bug variants and fixed behavior.
- **Important symbols/config**:
  - Shared state: `notify_me`, `notified`, `event`, `req`, `notifier_done`.
  - `CHECK_REQ` toggles invariant style and enables `USE_NOTIFY_ME`.
  - `BUG1`/`BUG2` alter ordering/conditional event signaling in notifier.
  - `AIO_POLL` macro encapsulates waiter-side poll/reset protocol (`atomic { old = notified; notified = 0; }`).
  - Two `never`-claim modes:
    - `CHECK_REQ`: `req` must eventually clear.
    - default: `event` must keep transitioning while notifier active.
- **Dependencies**: SPIN LTL/never-claim checking, fairness-sensitive behavior (`./a.out -a -f` per header instructions).
- **Integration role**: Regression model showing which invariants catch which bug classes in aio notification logic.
- **Risks**:
  - Invariant sensitivity: comment notes `CHECK_REQ` misses `BUG1`.
  - Liveness interpretation can depend on scheduler/fairness assumptions.
- **Study notes**:
  - Focus on ordering of `event` and `notified` writes.
  - Compare bug variants to understand why one invariant is insufficient.

### `sources/virtualization-containers/qemu/docs/spin/aio_notify_bug.promela`
- **Purpose**: Isolates lost-wakeup bug caused by clearing notifier/event state in wrong order during poll.
- **Important symbols/config**:
  - Shared state: `notify_me`, `event`, `req`, `notifier_done`.
  - `CHECK_REQ` and `USE_NOTIFY_ME` as optional optimization/invariant path.
  - `AIO_POLL` ordering differs by `BUG`:
    - buggy: `req = 0; event = 0;`
    - fixed: `event = 0; req = 0;`
  - Same two never-claim styles as above (request eventual clear vs event toggling liveness).
- **Dependencies**: SPIN model checking with optional bug injection (`-DBUG`).
- **Integration role**: Canonical ordering proof for `aio_notify` poll path; explains why clear-order matters.
- **Risks**:
  - Very abstract event model; does not encode full platform wakeup primitives.
  - Temporary waiter process changes state-space and may mask/expose edge interleavings.
- **Study notes**:
  - This file is best for demonstrating “one-line reorder fixes concurrency bug.”
  - Validate both invariant modes to see tradeoffs in bug detectability.

### `sources/virtualization-containers/qemu/docs/spin/tcg-exclusive.promela`
- **Purpose**: Models TCG exclusive-section protocol (`start_exclusive/end_exclusive/cpu_exec_start/cpu_exec_end`) from `cpu-common.c`.
- **Important symbols/config**:
  - Tunables: `N_CPUS`, `N_EXCLUSIVE`, `N_CYCLES`, `USE_MUTEX`, `TEST_EXPENSIVE`.
  - Core state: `mutex`, condition counters (`exclusive_cond`, `exclusive_resume`), `pending_cpus`, `running[]`, `has_waiter[]`.
  - Two execution-path implementations:
    - `USE_MUTEX`: fully mutexed.
    - default: wait-free fast path with mutex only under contention.
  - Properties:
    - `SAFETY`: never simultaneous `in_exclusive && in_cpu`.
    - `LIVENESS`: all CPU/exclusive actors eventually complete configured cycles.
  - `never` claim checks `[] SAFETY && <>[] LIVENESS` via negated monitor.
- **Dependencies**: Promela macro modeling of mutex/condvar behavior (`COND_WAIT`, `COND_BROADCAST`), parameterized state-space sizing.
- **Integration role**: Formal validation harness for QEMU exclusive execution protocol under different scalability/performance configurations.
- **Risks**:
  - State explosion for lock-free path at higher CPU counts (documented memory/time cost).
  - Condition-variable model uses integer epochs, not exact OS semantics.
- **Study notes**:
  - Start with defaults (`N_CPUS=2`) to understand invariants, then increase CPUs and toggle `USE_MUTEX`.
  - Inspect how `pending_cpus` reaches `1` as the handoff condition for exclusive entry.

### `sources/virtualization-containers/qemu/docs/spin/win32-qemu-event.promela`
- **Purpose**: Models Win32 `QemuEvent` with userspace fast path layered over raw event primitives.
- **Important symbols/config**:
  - Raw primitive abstraction: `RAW_SET/RAW_RESET/RAW_WAIT`.
  - Fast-path state machine:
    - `EV_SET`, `EV_FREE`, `EV_BUSY`, `state`.
    - `SET` uses modeled `xchg`.
    - `WAIT` uses modeled `cas` transition `EV_FREE -> EV_BUSY`, with fallback to `RAW_WAIT`.
    - `RESET` conditionally marks free.
  - Processes: `waiter` waits for `value`; `notifier` sets `value` then signals.
  - Assertion: waiter must observe `value` true.
- **Dependencies**: Promela atomics emulate lock-free `xchg/cas`; optional `#if 0` mode to test raw-event sanity only.
- **Integration role**: Proof sketch that optimized event-path preserves basic wakeup semantics of raw Win32 event.
- **Risks**:
  - Simplified single-value scenario; broader contention/multi-waiter cases are not represented.
  - Atomic blocks approximate but do not fully model hardware memory-order subtleties.
- **Study notes**:
  - Compare `#if 0` basic mode vs full mode to isolate fast-path correctness obligations.
  - Key invariant is avoiding `EV_FREE` after wait-path decision (`assert(tmp1 != EV_FREE)`).

