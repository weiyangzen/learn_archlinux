# Research: sources/multimedia/libcamera/include/libcamera/base/event_dispatcher_poll.h

Source group: `group-025360-304290365f1f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/libcamera/include/libcamera/base/backtrace.h`
- **Purpose:** Declares `Backtrace`, a utility to capture and stringify call stacks.
- **Important symbols/config:** `toString(skipLevels)`, private capture paths `backtraceTrace()` and `unwindTrace()`, non-copyable via `LIBCAMERA_DISABLE_COPY`.
- **Dependencies:** STL `string/vector`; internal `private.h` gate and `class.h` macros.
- **Integration role:** Likely used by diagnostics/assert/logging paths to enrich failure reports.
- **Risks/study notes:** Header exposes two backend strategies but no policy detail; check implementation for platform fallbacks and thread-safety of collection.

### `sources/multimedia/libcamera/include/libcamera/base/bound_method.h`
- **Purpose:** Core type-erased method binding/invocation layer for signal-slot and cross-thread calls.
- **Important symbols/config:** `ConnectionType` (`Auto/Direct/Queued/Blocking`), `BoundMethodPack*`, `BoundMethodBase::activatePack`, concrete binders (`Functor`, `Member`, `Static`).
- **Dependencies:** `<tuple>`, `<type_traits>`, `<memory>`; forward `Object`; ties to message dispatch through packs.
- **Integration role:** Execution substrate behind `Signal`, `Object::invokeMethod`, and queued invocation messaging.
- **Risks/study notes:** Uses casts between erased/base types; correctness depends on matching pack/signature. Non-void queued async returns default `R()` when not sync, which can hide latency/ordering assumptions.

### `sources/multimedia/libcamera/include/libcamera/base/class.h`
- **Purpose:** Shared class utility macros and a lightweight PIMPL-like `Extensible` base.
- **Important symbols/config:** copy/move deletion macros; `LIBCAMERA_DECLARE_PRIVATE/PUBLIC`; `Extensible::Private` with `_o()` back-pointer and `_d()` accessors.
- **Dependencies:** `<memory>`.
- **Integration role:** Standardizes ABI-hiding/private-data patterns across library classes.
- **Risks/study notes:** Macro-heavy API can obscure ownership/lifetime; verify how `Extensible::Private::o_` is initialized and validity windows.

### `sources/multimedia/libcamera/include/libcamera/base/event_dispatcher.h`
- **Purpose:** Abstract event-loop dispatcher interface.
- **Important symbols/config:** notifier/timer register/unregister methods, `processEvents()`, `interrupt()`.
- **Dependencies:** internal private-header gate; forward decls for `EventNotifier`, `Timer`.
- **Integration role:** Pluggable backend contract used by thread/event-loop infrastructure.
- **Risks/study notes:** No threading contract in header; implementation must define reentrancy and interrupt semantics.

### `sources/multimedia/libcamera/include/libcamera/base/event_dispatcher_poll.h`
- **Purpose:** Poll-based concrete `EventDispatcher`.
- **Important symbols/config:** fd→notifier map, timer list, `eventfd_` interrupt channel, `processingEvents_`, helper stages (`processInterrupt/Notifiers/Timers`).
- **Dependencies:** `event_dispatcher.h`, `unique_fd.h`, STL map/list/vector, `pollfd`.
- **Integration role:** Default Unix-style backend bridging fd readiness + timers into object/message world.
- **Risks/study notes:** Ordering between timers and fd events may matter; inspect unregister-during-callback handling and `processingEvents_` race protection.

### `sources/multimedia/libcamera/include/libcamera/base/event_notifier.h`
- **Purpose:** `Object` wrapping a single fd readiness interest.
- **Important symbols/config:** `Type` (`Read/Write/Exception`), enable/disable state, `Signal<> activated`, `message()` override.
- **Dependencies:** `object.h`, `signal.h`, private gate.
- **Integration role:** User-facing event source registered with dispatcher and emitted via signals.
- **Risks/study notes:** Needs strict thread affinity with owning `Thread`; check message type handling in implementation when toggling enabled state.

### `sources/multimedia/libcamera/include/libcamera/base/file.h`
- **Purpose:** RAII file I/O + mmap wrapper.
- **Important symbols/config:** `MapFlag`, `OpenModeFlag`, `open/close/read/write/seek/size`, `map/unmap`, tracked map table `maps_`, stored `error_`.
- **Dependencies:** `flags.h`, `span.h`, `unique_fd.h`, STL map/string.
- **Integration role:** Common low-level file abstraction for internal modules/IPA utilities.
- **Risks/study notes:** API returns bool/ssize_t with side-channel `error()`; callers must check both. Mapping lifetime correctness depends on `unmapAll()` behavior on close/destruct.

### `sources/multimedia/libcamera/include/libcamera/base/flags.h`
- **Purpose:** Type-safe bitflag wrapper for enum classes.
- **Important symbols/config:** `template<class E> class Flags`, operator overload set, `flags_enable_operators` opt-in, `LIBCAMERA_FLAGS_ENABLE_OPERATORS`.
- **Dependencies:** `<type_traits>`.
- **Integration role:** Shared mechanism for strongly typed option sets across base APIs (`File`, `MemFd`, etc.).
- **Risks/study notes:** Equality operators are non-`const` here; may constrain use in const contexts depending on compiler acceptance.

### `sources/multimedia/libcamera/include/libcamera/base/log.h`
- **Purpose:** Logging categories/messages/macros and assertion integration.
- **Important symbols/config:** `LogSeverity`, `LogCategory` with atomic severity, `LOG_DECLARE/DEFINE_CATEGORY`, `LogMessage`, `Loggable`, `LOG(...)` macro dispatch, `ASSERT`.
- **Dependencies:** `class.h`, `utils.h`, STL stream/atomic/string_view.
- **Integration role:** Unified diagnostics pipeline used globally, including fatal assertions in debug builds.
- **Risks/study notes:** Macro-based control flow (`switch` trick) can surprise during debugging. Category creation lifetime managed by `Logger` (not shown), worth verifying shutdown ordering.

### `sources/multimedia/libcamera/include/libcamera/base/memfd.h`
- **Purpose:** Helper for anonymous in-memory file creation.
- **Important symbols/config:** `MemFd::create(name, size, seals)`, `Seal` flags (`Shrink/Grow`).
- **Dependencies:** `flags.h`, `unique_fd.h`, private gate.
- **Integration role:** Provides sealed shared-memory-like backing fds for IPC/buffer metadata patterns.
- **Risks/study notes:** `Seal` set is limited in header; platform support and failure behavior must be checked in implementation.

### `sources/multimedia/libcamera/include/libcamera/base/meson.build`
- **Purpose:** Build/install manifest for base headers.
- **Important symbols/config:** separates `libcamera_base_public_headers` vs `libcamera_base_private_headers`; only public list is installed.
- **Dependencies:** Meson variables (`libcamera_include_dir`) and install machinery.
- **Integration role:** Encodes API boundary: private headers may exist in tree but are not part of public stable API.
- **Risks/study notes:** Keep lists synchronized with code moves; misplaced header classification can leak unstable interfaces.

### `sources/multimedia/libcamera/include/libcamera/base/message.h`
- **Purpose:** Message primitives for thread-bound object communication.
- **Important symbols/config:** `Message::Type` values (`InvokeMessage`, `ThreadMoveMessage`, `DeferredDelete`, user range), `registerMessageType()`, `InvokeMessage` carrying bound method pack + optional `Semaphore`.
- **Dependencies:** `bound_method.h`, `<atomic>`, private gate.
- **Integration role:** Transport for queued invocations, deferred deletion, and object thread migration mechanics.
- **Risks/study notes:** Ownership is mixed (`unique_ptr<Message>` elsewhere, raw `BoundMethodBase*` here); verify deletion paths, especially `deleteMethod_` and semaphore signaling on failures.

### `sources/multimedia/libcamera/include/libcamera/base/mutex.h`
- **Purpose:** Mutex/locker/condition-variable wrappers with Clang thread-safety annotations.
- **Important symbols/config:** `Mutex`, `MutexLocker`, `ConditionVariable`, TSA attributes on lock APIs; DOXYGEN fallback stubs.
- **Dependencies:** STL mutex/CV; `thread_annotations.h`.
- **Integration role:** Internal synchronization primitives used by semaphore/thread/message internals with static-analysis hints.
- **Risks/study notes:** Annotation coverage helps only under clang; runtime semantics still standard mutex behavior.

### `sources/multimedia/libcamera/include/libcamera/base/object.h`
- **Purpose:** Core base object with parent/child ownership, thread affinity, and message posting.
- **Important symbols/config:** `deleteLater()`, `postMessage()`, templated `invokeMethod()`, `moveToThread()`, virtual `message()`, signal connection bookkeeping.
- **Dependencies:** `bound_method.h`, `class.h`, STL containers.
- **Integration role:** Central actor model for libcamera base runtime; many facilities build on this.
- **Risks/study notes:** Cross-thread moves and pending message counts are sensitive to ordering; inspect `notifyThreadMove()` and destruction behavior to avoid use-after-free races.

### `sources/multimedia/libcamera/include/libcamera/base/private.h`
- **Purpose:** Compile-time guard preventing private headers from entering public API builds.
- **Important symbols/config:** `#ifndef LIBCAMERA_BASE_PRIVATE #error ...`.
- **Dependencies:** preprocessor only.
- **Integration role:** Enforces internal/public boundary at include time.
- **Risks/study notes:** Correct definition scope of `LIBCAMERA_BASE_PRIVATE` is critical in build system and IPA modules.

### `sources/multimedia/libcamera/include/libcamera/base/regex.h`
- **Purpose:** Wrapper around `<regex>` with GCC diagnostic suppression for specific ASan+opt warnings.
- **Important symbols/config:** conditional `#pragma GCC diagnostic ignored "-Wmaybe-uninitialized"`.
- **Dependencies:** `private.h`, compiler macros, `<regex>`.
- **Integration role:** Centralized include shim to avoid repeated warning workarounds.
- **Risks/study notes:** Compiler-conditional hacks can age poorly; revalidate against newer GCC/ASan behavior.

### `sources/multimedia/libcamera/include/libcamera/base/semaphore.h`
- **Purpose:** Counting semaphore built from `Mutex` + `ConditionVariable`.
- **Important symbols/config:** `available/acquire/tryAcquire/release`, guarded `available_`.
- **Dependencies:** `mutex.h`, TSA annotations, private gate.
- **Integration role:** Synchronization primitive used for blocking queued calls (`ConnectionTypeBlocking`) and internal coordination.
- **Risks/study notes:** Fairness/spurious wakeup handling must be checked in implementation.

### `sources/multimedia/libcamera/include/libcamera/base/shared_fd.h`
- **Purpose:** Shared-ownership file descriptor RAII wrapper.
- **Important symbols/config:** `SharedFD`, nested `Descriptor` with optional duplication, `dup()` to create `UniqueFD`.
- **Dependencies:** `<memory>`, forward `UniqueFD`.
- **Integration role:** Allows fd sharing across objects/modules without manual refcounting.
- **Risks/study notes:** Equality compares integer fd values, not ownership identity; aliasing assumptions should be explicit in callers.

### `sources/multimedia/libcamera/include/libcamera/base/signal.h`
- **Purpose:** Signal-slot implementation with object-aware connection types and functor/member/static targets.
- **Important symbols/config:** `SignalBase` slot list, templated `Signal<Args...>::connect/disconnect/emit`, copy-on-emit slot list snapshot.
- **Dependencies:** `<functional>`, `<list>`, `<type_traits>`, `bound_method.h`.
- **Integration role:** Event propagation backbone across base runtime objects and async dispatch.
- **Risks/study notes:** Raw `BoundMethodBase*` storage means disconnect/destructor correctness is crucial; verify `SignalBase` implementation for locking/thread-safety policy.

### `sources/multimedia/libcamera/include/libcamera/base/span.h`
- **Purpose:** C++11-compatible `std::span`-like view type.
- **Important symbols/config:** fixed-extent and dynamic-extent specializations, `first/last/subspan`, iterator and tuple interop helpers.
- **Dependencies:** `<array>`, `<iterator>`, `<limits>`, `<type_traits>`.
- **Integration role:** Zero-copy buffer view abstraction used across APIs (e.g., file I/O, affinity CPU list).
- **Risks/study notes:** Bounds are mostly caller-validated at runtime for dynamic spans; fixed-extent static assertions catch only compile-time-known mismatches.

### `sources/multimedia/libcamera/include/libcamera/base/thread.h`
- **Purpose:** Thread abstraction with event loop integration and object/message dispatch.
- **Important symbols/config:** lifecycle (`start/exit/wait`), affinity API, `finished` signal, static `current/currentId`, message dispatch/removal, `run()/exec()`.
- **Dependencies:** `message.h`, `signal.h`, `span.h`, `utils.h`, `<thread>`.
- **Integration role:** Execution context for `Object` affinity and event dispatcher operation.
- **Risks/study notes:** Need implementation review for shutdown race handling (`exit` vs pending messages) and affinity failure semantics.

### `sources/multimedia/libcamera/include/libcamera/base/thread_annotations.h`
- **Purpose:** Macro layer for Clang thread safety attributes, no-op on non-clang.
- **Important symbols/config:** full TSA macro set (`GUARDED_BY`, `REQUIRES`, `ACQUIRE`, etc.).
- **Dependencies:** `private.h`; compiler feature macros.
- **Integration role:** Enables compile-time concurrency linting without portability penalty.
- **Risks/study notes:** Since non-clang compilers erase attributes, annotation drift can go unnoticed unless clang TSA is in CI.

### `sources/multimedia/libcamera/include/libcamera/base/timer.h`
- **Purpose:** Thread/event-loop integrated timer object.
- **Important symbols/config:** `start(duration|deadline)`, `stop`, `isRunning`, `deadline`, `timeout` signal, `message()` override.
- **Dependencies:** `object.h`, `signal.h`, chrono, private gate.
- **Integration role:** Scheduled callback mechanism managed by event dispatcher.
- **Risks/study notes:** Correct behavior depends on dispatcher timer ordering and thread affinity; inspect re-start semantics and deadline update atomicity.

### `sources/multimedia/libcamera/include/libcamera/base/unique_fd.h`
- **Purpose:** Move-only RAII owner for a single file descriptor.
- **Important symbols/config:** `release`, `reset`, `swap`, `isValid/get`; copy disabled.
- **Dependencies:** `class.h` for disable-copy macro; `<utility>`.
- **Integration role:** Fundamental ownership building block used by `File`, `EventDispatcherPoll`, `MemFd`, `SharedFD`.
- **Risks/study notes:** Ensure `reset()` handles `close()` errors appropriately in implementation (header does not expose policy).

### `sources/multimedia/libcamera/include/libcamera/base/utils.h`
- **Purpose:** Broad utility collection (path/env/string/time/math/iterators/scope-exit/type helpers).
- **Important symbols/config:** `overloaded`, `map_keys`, `set_overlap`, time aliases/converters, `hex` formatting, `join/split`, `alignUp/Down`, `reverse/enumerate`, `Duration`, `abs_diff`, `to_underlying`, `ScopeExitActions`, `scope_exit`, `defopt`.
- **Dependencies:** extensive STL + POSIX (`sys/time.h`), `class.h`, `private.h`; defines `O_TMPFILE` fallback.
- **Integration role:** Shared foundational helpers used across many modules, reducing repeated boilerplate.
- **Risks/study notes:** Large grab-bag header increases compile coupling; useful to track which helpers are hot-path vs convenience to control bloat and ODR/ABI exposure.

