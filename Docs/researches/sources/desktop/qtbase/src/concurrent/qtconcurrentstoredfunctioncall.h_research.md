# Research: sources/desktop/qtbase/src/concurrent/qtconcurrentstoredfunctioncall.h

Source group: `group-014128-7f2da325cfb3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/concurrent/CMakeLists.txt`
- **Purpose:** Declares and builds Qt’s `Concurrent` module and registers its docs.
- **Important symbols/config:** `qt_internal_add_module(Concurrent)`, compile defines (`QT_NO_CONTEXTLESS_CONNECT`, `QT_NO_FOREACH`, etc.), `NO_PRIVATE_MODULE`, `EXCEPTIONS`, PCH path.
- **Dependencies:** Private link to `Qt::CorePrivate`; public link to `Qt::Core`.
- **Integration role:** Central build manifest wiring all concurrent headers/sources into one module.
- **Risks:** Architecture-specific MSVC/i386 linker base (`/BASE:0x66000000`) is legacy-sensitive and easy to miss in cross-platform debugging.
- **Study notes:** Treat this as the entry point for “what ships” and feature toggles for the whole concurrent subsystem.

### FILE: `sources/desktop/qtbase/src/concurrent/qtaskbuilder.h`
- **Purpose:** Implements fluent task configuration API used by `QtConcurrent::task()`.
- **Important symbols/config:** `QTaskBuilder<Task, Args...>`, `spawn()`, `spawn(FutureResult::Ignore)`, `withArguments()`, `onThreadPool()`, `withPriority()`, `TaskStartParameters`.
- **Dependencies:** `TaskResolver`, `StoredFunctionCall`, `DecayedTuple`, `QThreadPool`, QFuture machinery via `qtconcurrentstoredfunctioncall.h`.
- **Integration role:** Thin high-level frontend over stored-call + run base internals.
- **Risks:** `withArguments()` is one-shot (static_assert); reference lifetime hazards if callers use `std::ref`; `spawn(Ignore)` discards future/cancellation/exception access.
- **Study notes:** Compare with `run()` path; both converge on `TaskResolver` and `TaskStartParameters`.

### FILE: `sources/desktop/qtbase/src/concurrent/qtaskbuilder.qdoc`
- **Purpose:** API docs for `QTaskBuilder`.
- **Important symbols/config:** Documents `InvokeResultType`, `FutureResult::Ignore`, and compile-time constraints (single `withArguments`, non-empty args).
- **Dependencies:** Mirrors behavior in `qtaskbuilder.h`.
- **Integration role:** User-facing contract for fluent task configuration.
- **Risks:** Doc/code drift possible around template constraints and return-type deduction details.
- **Study notes:** Use this to validate expected semantics before reading template-heavy implementation.

### FILE: `sources/desktop/qtbase/src/concurrent/qtconcurrent_global.h`
- **Purpose:** Minimal global include shim for QtConcurrent.
- **Important symbols/config:** Includes `QtCore/qglobal.h` and `qtconcurrentexports.h`.
- **Dependencies:** Core Qt global config/export macros.
- **Integration role:** Common include root for most concurrent headers.
- **Risks:** None beyond macro visibility/order coupling.
- **Study notes:** Very low logic content; mainly ABI/export plumbing.

### FILE: `sources/desktop/qtbase/src/concurrent/qtconcurrentcompilertest.h`
- **Purpose:** SFINAE traits for compile-time capability checks.
- **Important symbols/config:** `IsIterable`, `IsDereferenceable`, `IsIterableValue`, `IsDereferenceableValue`.
- **Dependencies:** `<type_traits>` idioms via decltype/void_t; consumed by wrapper/type-deduction code.
- **Integration role:** Early validation layer for map/filter template overloads.
- **Risks:** Trait permissiveness can accept unusual types with `.begin/.end` but non-standard semantics.
- **Study notes:** Key to understanding overload resolution in `qtconcurrentfunctionwrappers.h`.

### FILE: `sources/desktop/qtbase/src/concurrent/qtconcurrentfilter.cpp`
- **Purpose:** Documentation-only TU for filter/filter-reduce APIs.
- **Important symbols/config:** QDoc pages and function docs (`filter`, `filtered`, `filteredReduced`, blocking variants, continuation caveat).
- **Dependencies:** Conceptually tied to filter headers/kernels; no runtime logic shown.
- **Integration role:** Defines user guidance and behavioral guarantees (e.g., reduce is single-threaded entry).
- **Risks:** If implementation changes, docs can become stale (especially ordering/continuation behavior).
- **Study notes:** Good for API intent; not useful for performance debugging.

### FILE: `sources/desktop/qtbase/src/concurrent/qtconcurrentfilter.h`
- **Purpose:** Public template API for parallel filter and filter-reduce (async + blocking, sequence + iterator).
- **Important symbols/config:** `filterInternal`, `filter`, `filtered`, `filteredReduced`, `blockingFilter`, `blockingFiltered`, `blockingFilteredReduced`; defaults `UnorderedReduce | SequentialReduce`; heavy SFINAE guards.
- **Dependencies:** `qtconcurrentfilterkernel.h`, `qtconcurrentfunctionwrappers.h`, `QThreadPool::globalInstance`.
- **Integration role:** Main overload surface mapping user calls to `startFiltered*` engines.
- **Risks:** Complex overload set can produce ambiguous diagnostics; implicit result-type deduction from reduce functors can surprise users.
- **Study notes:** Read together with `qtconcurrentfunctionwrappers.h` to decode enable_if branches.

### FILE: `sources/desktop/qtbase/src/concurrent/qtconcurrentfilterkernel.h`
- **Purpose:** Core execution kernels for filtering workflows.
- **Important symbols/config:** `qValueType`, `FilterKernel`, `FilteredReducedKernel`, `FilteredEachKernel`, `startFiltered*` helpers.
- **Dependencies:** `IterateKernel`, `MapKernel`/`ReduceKernel`, thread engine starters, `SequenceHolder1/2`.
- **Integration role:** Converts high-level filter calls into block-iterated, parallel map/filter plus serialized/ordered reduce phases.
- **Risks:** Value copying into intermediate vectors may be expensive; correctness depends on reduce option/order and side-effect-free keep predicates.
- **Study notes:** `FilteredEachKernel::setFilterMode(true)` explains multi-result QFuture filter semantics.

### FILE: `sources/desktop/qtbase/src/concurrent/qtconcurrentfunctionwrappers.h`
- **Purpose:** Type-deduction and callable-wrapper utilities for map/reduce/filter APIs.
- **Important symbols/config:** `PushBackWrapper`, `MapResultType`, `ReduceResultTypeHelper`, `isInvocable`, `isIterator_v`, `isInitialValueCompatible_v`, `MapSequenceResultType`.
- **Dependencies:** compiler traits, `qtconcurrentcompilertest.h`, `qtconcurrentreducekernel.h`, `QFuture`.
- **Integration role:** Central metaprogramming glue that drives return-type deduction and overload gating.
- **Risks:** Template error readability; edge cases for callable forms (overloaded `operator()`, member pointers, noexcept signatures).
- **Study notes:** If a user-facing signature “mysteriously” fails, start here.

### FILE: `sources/desktop/qtbase/src/concurrent/qtconcurrentiteratekernel.cpp`
- **Purpose:** Implements adaptive block sizing used by parallel for-style iteration kernels.
- **Important symbols/config:** `BlockSizeManager`, `TargetRatio=100`, `timeBeforeUser/timeAfterUser`, median-based growth of `m_blockSize`.
- **Dependencies:** `QDeadlineTimer`, `Median`, thread pool max-thread count.
- **Integration role:** Runtime tuning to reduce scheduling/control overhead versus user-work time.
- **Risks:** Heuristic tuning may underperform for noisy workloads; timing sensitivity across platforms.
- **Study notes:** Understand this before changing iteration granularity/performance behavior.

### FILE: `sources/desktop/qtbase/src/concurrent/qtconcurrentiteratekernel.h`
- **Purpose:** Generic iterator-driven thread-engine kernel framework.
- **Important symbols/config:** `IterateKernel<Iterator,T>`, `ResultReporter`, `DefaultValueContainer`, `selectIteration` (random-access uses indexed for-loop mode), atomic indices/counters.
- **Dependencies:** `ThreadEngine`, `BlockSizeManager`, `Median`, atomics, iterator traits.
- **Integration role:** Foundation that map/filter kernels subclass for execution, progress reporting, pausing, throttling.
- **Risks:** Non-random-access iterators run in single-iterator-thread mode; comments note input-iterator caveat; progress semantics rely on known iteration count.
- **Study notes:** This is the central execution skeleton for most Concurrent algorithms.

### FILE: `sources/desktop/qtbase/src/concurrent/qtconcurrentmap.cpp`
- **Purpose:** Documentation-only TU for map/mapped/mappedReduced APIs.
- **Important symbols/config:** QDoc for `ReduceOption`, map/reduce usage patterns, include optimization, continuation caveat.
- **Dependencies:** Mirrors behavior of map headers/kernels.
- **Integration role:** Canonical user-facing behavior and examples.
- **Risks:** Potential doc drift with template overload evolution.
- **Study notes:** Useful semantic overview; no executable logic.

### FILE: `sources/desktop/qtbase/src/concurrent/qtconcurrentmap.h`
- **Purpose:** Public template API for map/mapped/mappedReduced (async + blocking).
- **Important symbols/config:** `map`, `mapped`, `mappedReduced`, `blockingMap`, `blockingMapped`, `blockingMappedReduced`; deduced result type via `ReduceResultTypeHelper`; default reduce options.
- **Dependencies:** `qtconcurrentmapkernel.h`, `qtconcurrentreducekernel.h`, function-wrapper traits.
- **Integration role:** Dispatch layer from user API to kernel starters and reducers.
- **Risks:** Large overload matrix increases ambiguity risk; subtle constraints around initial value compatibility and iterator-vs-sequence resolution.
- **Study notes:** Pair with `qtconcurrentmapkernel.h` for control flow and data flow.

### FILE: `sources/desktop/qtbase/src/concurrent/qtconcurrentmapkernel.h`
- **Purpose:** Concrete kernels for map, mapped (multi-result), and mappedReduced workflows.
- **Important symbols/config:** `MapKernel`, `MappedEachKernel`, `MappedReducedKernel`, `startMap/startMapped/startMappedReduced`, `SequenceHolder1`.
- **Dependencies:** `IterateKernel`, `ReduceKernel`, wrapper type traits for intermediate result type.
- **Integration role:** Execution backend behind map API surface.
- **Risks:** Intermediate result buffering/copying costs; map functor side effects must be thread-safe.
- **Study notes:** `SequenceHolder` clearing in `finish()` is intentional lifetime control before finished signal.

### FILE: `sources/desktop/qtbase/src/concurrent/qtconcurrentmedian.h`
- **Purpose:** Small rolling-median utility for runtime heuristics.
- **Important symbols/config:** `Median::BufferSize=7`, cached `currentMedian`, dirty flag, `addValue()`, `median()`.
- **Dependencies:** `<algorithm>`, `<cstring>`.
- **Integration role:** Used by `BlockSizeManager` to stabilize timing decisions.
- **Risks:** Very small sample window may oscillate under bursty workloads.
- **Study notes:** Pure utility; no Qt threading primitives inside.

### FILE: `sources/desktop/qtbase/src/concurrent/qtconcurrentreducekernel.h`
- **Purpose:** Reduction queueing/ordering engine shared by map-reduce and filter-reduce.
- **Important symbols/config:** `IntermediateResults<T>`, `ReduceOption/ReduceOptions`, queue limits (`ReduceQueueStartLimit`, `ReduceQueueThrottleLimit`), `ReduceKernel::runReduce/finish`.
- **Dependencies:** `QMap`, `QMutex`, `QThreadPool`, atomics via surrounding engine, `std::invoke`.
- **Integration role:** Serializes reduce invocations as required and manages ordered/unordered progress with throttling signals.
- **Risks:** Queue growth/backpressure impacts memory and throughput; unordered mode temporarily sets `progress=-1` and flushes map copies.
- **Study notes:** Core place to inspect ordering guarantees and throttle behavior.

### FILE: `sources/desktop/qtbase/src/concurrent/qtconcurrentrun.cpp`
- **Purpose:** Documentation-only TU for `QtConcurrent::run` (basic and promise modes).
- **Important symbols/config:** Usage/constraints for overloaded functions, member functions, promise semantics (start/finish handled internally), suspend/cancel/progress behaviors.
- **Dependencies:** Reflects `run.h` + stored-call/run-base internals.
- **Integration role:** Defines expected contract for the simplest task-launch API.
- **Risks:** User confusion around overload resolution and promise signature requirements if docs and diagnostics differ.
- **Study notes:** Key reference for choosing between `run()` and `task()` APIs.

### FILE: `sources/desktop/qtbase/src/concurrent/qtconcurrentrun.h`
- **Purpose:** Public templated `QtConcurrent::run` entry points.
- **Important symbols/config:** Overloads for explicit pool/global pool, promise-type-hinted overloads, `Q_NODISCARD_X` guidance, `std::reference_wrapper` overload.
- **Dependencies:** `qtconcurrentrunbase.h`, `qtconcurrentstoredfunctioncall.h`, `TaskResolver`.
- **Integration role:** Front door that packages callable+args into decayed tuple and dispatches to resolver path.
- **Risks:** Promise-vs-non-promise resolution can be subtle for overloaded callables/functors.
- **Study notes:** `Q_NODISCARD` message hints preferred `QThreadPool::start()` when no future is needed.

### FILE: `sources/desktop/qtbase/src/concurrent/qtconcurrentrunbase.h`
- **Purpose:** Base runnable/future infrastructure for stored function tasks.
- **Important symbols/config:** `TaskStartParameters{threadPool, priority}`, `RunFunctionTaskBase<T>::start/run`, exception-to-future reporting.
- **Dependencies:** `QFutureInterface`, `QRunnable`, `QThreadPool`, `QPromise` ecosystem indirectly.
- **Integration role:** Shared execution skeleton used by stored-call task types.
- **Risks:** Null thread pool path cancels immediately; exception behavior depends on `QT_NO_EXCEPTIONS`.
- **Study notes:** This is where scheduling priority and lifecycle hooks are actually applied.

### FILE: `sources/desktop/qtbase/src/concurrent/qtconcurrentstoredfunctioncall.h`
- **Purpose:** Template machinery for invoking stored callables (with and without `QPromise` first-arg mode).
- **Important symbols/config:** `InvokeResultType`, `DecayedTuple`, `StoredFunctionCall`, `StoredFunctionCallWithPromise`, `FunctionResolver`, `TaskResolver`.
- **Dependencies:** `RunFunctionTaskBase`, `QPromise`, `ArgResolver` traits from Qt private utilities.
- **Integration role:** Core resolver layer used by both `run()` and `task().spawn()`.
- **Risks:** Template diagnostics are complex; move/copy result reporting path depends on result type traits; promise mode strictly enforces `void` return + first `QPromise<T>&`.
- **Study notes:** Best file for understanding compile-time dispatch between direct invoke and promise-injected invoke.

### FILE: `sources/desktop/qtbase/src/concurrent/qtconcurrenttask.h`
- **Purpose:** Public `QtConcurrent::task()` helper exposing fluent builder entry.
- **Important symbols/config:** `task(Task&&)` returns `QTaskBuilder`.
- **Dependencies:** `qtaskbuilder.h`.
- **Integration role:** Lightweight API wrapper over builder-based configuration flow.
- **Risks:** Mostly ergonomic; same lifetime/callable constraints as builder internals.
- **Study notes:** Minimal code; semantics live in `qtaskbuilder.h` and docs.

### FILE: `sources/desktop/qtbase/src/concurrent/qtconcurrenttask.qdoc`
- **Purpose:** Documentation page for `QtConcurrent::task` fluent API.
- **Important symbols/config:** Explains builder chaining, `withArguments`, custom pool/priority, `FutureResult::Ignore`, promise-compatible tasks.
- **Dependencies:** Tracks behavior of `qtaskbuilder.h` and shared run infrastructure.
- **Integration role:** User-facing guidance for configurable task launch scenarios.
- **Risks:** Potential mismatch if builder constraints evolve.
- **Study notes:** Useful for migration decisions (`run()` vs `task()`).

### FILE: `sources/desktop/qtbase/src/concurrent/qtconcurrentthreadengine.cpp`
- **Purpose:** Implements core thread-engine runtime orchestration and barrier logic.
- **Important symbols/config:** `ThreadEngineBarrier` acquire/release/wait/releaseUnlessLast, `ThreadEngineBase::run/startThreads/threadExit/threadThrottleExit`, exception handling.
- **Dependencies:** `QThreadPool`, atomics, semaphore, future interface.
- **Integration role:** Shared runtime that all Iterate/Map/Filter kernels execute on.
- **Risks:** Concurrency correctness is delicate (count sign protocol, single waiter rule); throttling behavior influences suspension responsiveness and throughput.
- **Study notes:** Critical for debugging hangs, premature exits, and async finish behavior.

### FILE: `sources/desktop/qtbase/src/concurrent/qtconcurrentthreadengine.h`
- **Purpose:** Declares generic thread engine abstractions and starter wrappers.
- **Important symbols/config:** `ThreadEngineBarrier`, `ThreadEngineBase`, `ThreadEngine<T>`, `ThreadEngineStarter`, `startThreadEngine`.
- **Dependencies:** Qt core threading/future primitives (`QThreadPool`, `QFutureInterface`, `QSemaphore`, atomics, exceptions).
- **Integration role:** Type-erased orchestration layer used by map/filter/reduce kernels and starters.
- **Risks:** Ownership/lifetime relies on async finish deleting `futureInterface` and `this`; misuse in custom engines can leak or double-delete.
- **Study notes:** Understand starter conversion (`operator QFuture<T>()`) to trace when work actually becomes asynchronous.

