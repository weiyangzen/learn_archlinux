# Research: sources/gaming/wine/dlls/rtworkq/rtworkq.spec

Source group: `group-019395-94ffc965fb16`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/rtworkq/Makefile.in`
**Purpose**
- Build definition for Wine’s `rtworkq.dll` implementation.

**Important symbols/configuration**
- `MODULE = rtworkq.dll`
- `IMPORTLIB = rtworkq`
- `IMPORTS = ole32`
- `SOURCES = queue.c` (single translation unit).

**Dependencies**
- Links against `ole32` (used by `queue.c` for MTA usage APIs like `CoIncrementMTAUsage`/`CoDecrementMTAUsage`).

**Integration role**
- Declares this DLL as a Media Foundation-style runtime work queue component with one core implementation file.

**Risks**
- Single-source build means most behavior and ABI surface are concentrated in `queue.c`; regressions there affect entire module.

**Study notes**
- Build graph is intentionally small; deep behavior review should focus on `queue.c` and `.spec` export coverage.

---

## `sources/gaming/wine/dlls/rtworkq/queue.c`
**Purpose**
- Core implementation of `rtworkq` queueing/scheduling APIs:
  - startup/shutdown lifecycle,
  - work queue allocation (system/user/shared/serial),
  - async result objects,
  - immediate, wait-based, timer-based, and periodic callback dispatch,
  - cancellation of pending wait/timer items.

**Important symbols/configuration**
- Queue IDs/flags mirroring MF constants:
  - `enum rtwq_callback_queue_id`, `enum rtwq_callback_flags`.
- Queue handle model:
  - `FIRST_USER_QUEUE_HANDLE`, `MAX_USER_QUEUE_HANDLES`,
  - `struct queue_handle user_queues[]`, generation-based handle validation.
- Work item keying/cancellation:
  - `WAIT_ITEM_KEY_MASK`, `SCHEDULED_ITEM_KEY_MASK`,
  - `get_item_key()`, `generate_item_key()`, `queue_cancel_item()`.
- Queue abstraction:
  - `struct queue_ops` (`init/shutdown/submit`),
  - implementations: `pool_queue_ops` and `serial_queue_ops`.
- Work item object:
  - `struct work_item` with COM-style lifetime (`IUnknown` vtbl) + threadpool object union (`TP_WORK/TP_WAIT/TP_TIMER`).
- Async result object/caching:
  - `struct async_result` implementing `IRtwqAsyncResult`,
  - LIFO cache (`async_result_cache_push/pop/clear`) and platform lock coupling.
- Lifecycle globals:
  - `startup_count`, `platform_lock`, `mta_cookie`,
  - `RtwqStartup()/RtwqShutdown()` manage standard queue + MTA usage.
- Synchronization:
  - global critical sections `queues_section`, `async_result_cache_section`,
  - per-queue `queue->cs`.

**Dependencies**
- Wine infrastructure: `wine/debug.h`, `wine/list.h`.
- Windows threadpool APIs: `CreateThreadpool*`, `SetThreadpool*`, wait/timer callback primitives.
- COM-style interfaces from `rtworkq.h` (`IRtwqAsyncResult`, `IRtwqAsyncCallback`) and `ole32` MTA APIs.

**Integration role**
- Acts as the runtime scheduler backend for exported `rtworkq` entry points in `.spec`.
- Bridges MF-style async callback contracts onto Win32 threadpool primitives.
- Provides partial compatibility: key APIs functional; many MMCSS/platform-registration APIs are present but return `E_NOTIMPL`.

**Risks**
- Concurrency complexity:
  - multiple lock domains (`queues_section`, per-queue `cs`, cache lock) increase deadlock/race review burden.
- Lifetime/refcount sensitivity:
  - cancellation path intentionally defers release until callback quiescence; subtle misuse risks UAF/double-release.
- Handle/key edge cases:
  - `next_item_key` and generation wrapping are handled, but long-running wrap scenarios are worth stress testing.
- Behavioral gaps:
  - many exported functions are stubs/`E_NOTIMPL`; apps expecting full MMCSS/deadline/platform-event behavior may fail or degrade.
- Serial queue semantics are nontrivial (reply-token advancement + chained queues), making regression risk higher.

**Study notes**
- Highest-value reading path:
  1. `RtwqStartup()/RtwqShutdown()` + `init_system_queues()/shutdown_system_queues()`
  2. `grab_queue()` / user queue allocation-lock-unlock flow
  3. `queue_submit_*` + callback handlers
  4. `queue_cancel_item()` cancellation safety logic
  5. async result cache and platform lock relationship.
- Comments indicate intentional Windows behavior matching (notably async-result caching and serial reply handling); preserve these when modifying.

---

## `sources/gaming/wine/dlls/rtworkq/rtworkq.spec`
**Purpose**
- Defines exported `rtworkq.dll` ABI surface and calling conventions for Wine.

**Important symbols/configuration**
- Exports core implemented APIs (e.g., `RtwqStartup`, `RtwqPutWorkItem`, `RtwqScheduleWorkItem`, `RtwqCancelWorkItem`, async-result/work-queue APIs).
- Marks several entries as `@ stub` (e.g., `RtwqCancelMultipleWaitingWorkItem`, `RtwqPutMultipleWaitingWorkItem`, `RtwqGetPlatform`).
- Uses `stdcall` signatures matching Windows expectations.

**Dependencies**
- Must stay synchronized with actual function implementations in `queue.c` and declarations in headers.

**Integration role**
- ABI contract boundary: loader-visible symbol map determines what Windows apps can import and what behavior they receive (implemented vs stubbed).

**Risks**
- Spec/implementation drift can cause runtime import failures or wrong call ABI behavior.
- Stubbed exports may satisfy linking but fail functional expectations at runtime.

**Study notes**
- For compatibility audits, compare `.spec` against:
  - implemented functions in `queue.c`,
  - explicit `FIXME` + `E_NOTIMPL` paths to identify partial feature coverage.

