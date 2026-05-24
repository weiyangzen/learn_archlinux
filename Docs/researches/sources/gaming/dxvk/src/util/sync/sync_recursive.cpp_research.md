# Research: sources/gaming/dxvk/src/util/sync/sync_recursive.cpp

Source group: `group-017829-672bb9b2034e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/dxvk/src/util/sync/sync_recursive.cpp`
- **Purpose:** Implements `RecursiveSpinlock` behavior: spin-based lock acquisition, recursive re-entry by owner thread, and release semantics.
- **Important symbols/config:** `RecursiveSpinlock::lock()` uses `spin(2000, ...)`; `try_lock()` uses `m_owner.compare_exchange_weak(expected=0, threadId, acquire)`; recursive depth tracked by `m_counter`; `unlock()` releases `m_owner` with `memory_order_release` when recursion depth reaches zero.
- **Dependencies:** `sync_recursive.h` (state/layout), `sync_spinlock.h` (`spin()`), and `dxvk::this_thread::get_id()` (thread identity).
- **Integration role:** Low-level primitive for very short critical sections that may re-enter from the same thread.
- **Risks:** No runtime owner check on `unlock()` (misuse can corrupt lock state); `m_counter` is non-atomic (assumes only owner mutates it); potential recursion-depth overflow; `compare_exchange_weak` may spuriously fail but outer `spin()` retries.
- **Study notes:** Depth model is “extra acquisitions”: first successful lock keeps `m_counter==0`; each recursive `try_lock()` increments; each `unlock()` decrements until final owner release.

### `sources/gaming/dxvk/src/util/sync/sync_recursive.h`
- **Purpose:** Declares recursive spinlock API and storage.
- **Important symbols/config:** `lock()`, `unlock()`, `try_lock()`; fields are `std::atomic<uint32_t> m_owner{0}` and `uint32_t m_counter{0}`.
- **Dependencies:** `<atomic>` and `../com/com_include.h` (likely platform/compiler utilities used across DXVK).
- **Integration role:** Header contract used by callers needing re-entrant spin-based mutual exclusion.
- **Risks:** Interface does not expose RAII guard, so correctness depends on balanced manual `lock/unlock`; no explicit diagnostics/assertions for wrong-thread unlock.
- **Study notes:** Recursive behavior is implemented in `.cpp`; this header intentionally keeps policy minimal.

### `sources/gaming/dxvk/src/util/sync/sync_signal.h`
- **Purpose:** Defines CPU-side fence abstractions (`Signal`) plus concrete `Fence` and `CallbackFence`, and a one-shot `SyncPoint` helper.
- **Important symbols/config:**  
  `Signal::{value, signal, wait}`;  
  `SyncPoint::synchronize()` waits once then clears `m_signal`;  
  `Fence` uses `atomic<uint64_t> m_value + mutex + condition_variable`;  
  `CallbackFence` adds `setCallback(value, fn)` and `m_callbacks` list.
- **Dependencies:** `../rc/util_rc.h` (`RcObject`, `Rc<T>` lifetime management), `../thread.h` (`dxvk::mutex`, `dxvk::condition_variable`), STL atomics/functional/list.
- **Integration role:** Coordination point between producer/consumer CPU threads around monotonically increasing progress values; callback variant supports deferred actions when fence thresholds are reached.
- **Risks:** Monotonic-increase requirement is documented but not enforced; `CallbackFence::signal()` executes callbacks while holding `m_mutex` (deadlock/reentrancy and latency risk if callbacks block or call back into fence); callback scan is O(n) per signal; `setCallback` copies callable via tuple construction (move-only functors may not work).
- **Study notes:** Both `wait()` methods use fast-path acquire load before locking, then predicate wait to handle races/spurious wakeups correctly.

### `sources/gaming/dxvk/src/util/sync/sync_spinlock.h`
- **Purpose:** Provides generic spin-wait helper and a lightweight non-fair `Spinlock`.
- **Important symbols/config:** `spin(spinCount, fn)` probes repeatedly, uses `_mm_pause` (x86) / `yield` (ARM64), then `dxvk::this_thread::yield()`; `Spinlock::lock()` uses `spin(200, ...)`; `try_lock()` does load+exchange; `unlock()` store-release to zero.
- **Dependencies:** `../thread.h` (thread yield), `../util_likely.h` (branch hints), architecture macros for pause/yield.
- **Integration role:** Fast lock for short, low-contention critical sections where kernel blocking would be too expensive.
- **Risks:** Starvation possible (no fairness); busy-wait under contention can burn CPU; `fn` in `spin()` is repeatedly invoked so callers must keep side effects safe/idempotent.
- **Study notes:** Two-phase `try_lock()` (read then exchange) reduces cache traffic when lock is clearly held.

### `sources/gaming/dxvk/src/util/sync/sync_ticketlock.h`
- **Purpose:** Defines fair ticket-based spinlock to avoid starvation seen in simple TAS spinlocks.
- **Important symbols/config:** `m_counter.fetch_add(1)` assigns ticket; lock spins until `m_serving == ticket`; unlock increments `m_serving` with release store.
- **Dependencies:** `<atomic>`, `../thread.h` (included, though no explicit yield/pause is used in this header).
- **Integration role:** Synchronization primitive for contention scenarios where FIFO fairness matters more than lowest uncontended latency.
- **Risks:** Tight spin loop has no pause/backoff/yield (power/perf impact under contention); no `try_lock`; 32-bit counters can theoretically wrap in very long-running/high-frequency use.
- **Study notes:** Fairness is explicit FIFO by ticket order; good candidate when one thread might otherwise monopolize lock access.

