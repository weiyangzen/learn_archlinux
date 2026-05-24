# Research: sources/desktop/qtbase/src/corelib/platform/wasm/qwasmsuspendresumecontrol.cpp

Source group: `group-014233-3dbd59fb096a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/corelib/platform/wasm/qstdweb.cpp`
- **Purpose**: Core WASM bridge layer for Web APIs (`ArrayBuffer`, `Blob`, `File`, `FileReader`, `Uint8Array`, Promise plumbing) and adapters to `QIODevice`; enables Qt Core file/data operations over browser objects.
- **Important symbols/config**:
  - `ChunkedFileReader` (256 KiB chunk streaming from JS to Wasm memory).
  - `Promise` handler chain management with explicit cleanup via trailing `finally`.
  - `haveAsyncify()/haveJspi()/canBlockCallingThread()` runtime feature gates.
  - `BlobIODevice`, `Uint8ArrayIODevice`, `FileSystemFileIODevice`, `FileSystemWritableFileStreamIODevice`.
  - `Q_CONSTRUCTOR_FUNCTION(usePotentialyUnusedSymbols)` hack to keep Emscripten symbols linked.
- **Dependencies**: `qstdweb_p.h`, `qwasmsuspendresumecontrol_p.h`, `qwasmglobal_p.h`, Emscripten (`val`, `html5`, threading), QtCore IO/event primitives.
- **Integration role**: Foundation used by higher WASM subsystems (local file engine, async event suspension, file system access API wrappers).
- **Risks**:
  - Manual lifetime (`new`/`delete this` in `ChunkedFileReader`) is fragile.
  - JS `Number` precision boundary (uses `uint53_t`), potential size/offset edge cases.
  - Extensive async-to-sync suspension can deadlock/misbehave if handler cleanup order breaks.
  - Multiple silent failure paths (`catchFunc` empty) reduce observability.
- **Study notes**: Trace `Promise::make -> adoptPromise -> QWasmSuspendResumeControl`; inspect callsites for whether `suspendExclusive()` is used on main/runtime thread safely.

## `sources/desktop/qtbase/src/corelib/platform/wasm/qstdweb_p.h`
- **Purpose**: Private API declarations for the C++ facade over browser DOM/File/Promise APIs plus WASM-specific IO devices.
- **Important symbols/config**:
  - `QT_WASM_EMSCRIPTEN_ASYNC` macro toggled by `QT_CONFIG(wasm_jspi)`.
  - Wrapper classes: `ArrayBuffer`, `Blob`, `File`, `FileList`, `FileReader`, `Uint8Array`.
  - Async primitives: `Promise`, `PromiseCallbacks`, `adoptPromise`, `suspendExclusive`.
  - IO bridge classes: `BlobIODevice`, `Uint8ArrayIODevice`, `FileSystem*IODevice`.
- **Dependencies**: Qt private headers (`qglobal_p`, `qwasmsuspendresumecontrol_p`), `emscripten::val`, optional Emscripten proxying/threading.
- **Integration role**: Contract used across WASM platform code; central type surface for file/event bridging.
- **Risks**:
  - Private header instability (explicitly non-API).
  - Template `Promise::make` assumes JS returns true `Promise`; failures are `qFatal`.
  - Mixed sync/async semantics hidden behind convenience APIs.
- **Study notes**: Map each wrapper method to JS API parity and identify where behavior diverges (sync wrapper over async browser ops).

## `sources/desktop/qtbase/src/corelib/platform/wasm/qwasmanimationdriver.cpp`
- **Purpose**: Implements `QAnimationDriver` on WASM using `requestAnimationFrame`, with timer fallback when RAF stalls.
- **Important symbols/config**:
  - `FallbackTimerInterval = 500`.
  - `getCurrentTimeFromTimeline()` uses `document.timeline.currentTime`.
  - `QWasmAnimationFrameMultiHandler` registration/unregistration lifecycle.
- **Dependencies**: `qwasmanimationdriver_p.h`, `qwasmsuspendresumecontrol_p.h`, Emscripten `val`, Qt animation/timer system.
- **Integration role**: Aligns Qt animation progression with browser refresh loop; keeps animations advancing in degraded conditions.
- **Risks**:
  - Fallback threshold heuristic may over/under-advance under tab throttling.
  - Duplicate connect/disconnect patterns must remain balanced.
  - Minor comment typos suggest low review rigor in this unit.
- **Study notes**: Validate behavior under hidden-tab throttling and timeline-unavailable browsers.

## `sources/desktop/qtbase/src/corelib/platform/wasm/qwasmanimationdriver_p.h`
- **Purpose**: Private declaration of WASM animation driver subclass.
- **Important symbols/config**:
  - `QWasmAnimationDriver : QAnimationDriver`.
  - State fields: `m_startTimestamp`, `m_currentTimestamp`, callback handle, fallback `QTimer`.
- **Dependencies**: QtCore animation abstractions and timer.
- **Integration role**: Header boundary consumed by event dispatcher/unified timer integration.
- **Risks**: Relies on callback handle correctness to avoid stale registrations/leaks.
- **Study notes**: Cross-check ownership/lifetime with `QWasmAnimationFrameMultiHandler` singleton.

## `sources/desktop/qtbase/src/corelib/platform/wasm/qwasmglobal.cpp`
- **Purpose**: Thread/main-thread execution helpers for WASM, including async trampoline dispatch.
- **Important symbols/config**:
  - `Q_GLOBAL_STATIC(emscripten::ProxyingQueue, proxyingQueue)`.
  - `runOnMainThread`, `runAsync`, `runOnMainThreadAsync`.
  - `trampoline()` wraps function and executes via `emscripten_async_call`.
- **Dependencies**: `qwasmglobal_p.h`, Emscripten threading/async APIs, Qt global static.
- **Integration role**: Shared utility used by socket/event code to avoid deadlocks and enforce main-thread affinity.
- **Risks**:
  - Heap allocation for deferred lambdas requires strict execution to avoid leaks.
  - Assertions assume correct runtime thread context.
- **Study notes**: Follow callers that use `runAsync` from callback paths to understand deadlock avoidance strategy.

## `sources/desktop/qtbase/src/corelib/platform/wasm/qwasmglobal_p.h`
- **Purpose**: Template utilities for proxying tasks to main runtime thread with/without threading support.
- **Important symbols/config**:
  - `proxyCall<T>`, specialization for `void`.
  - `runTaskOnMainThread` overloads (with provided queue or single-use queue).
  - Exported async/main-thread helpers.
- **Dependencies**: Emscripten proxying/threading, Qt config macros.
- **Integration role**: Low-level primitive for safe cross-thread operation in WASM builds.
- **Risks**:
  - Synchronous proxying can block caller; misuse in hot paths may hurt responsiveness.
  - Different behavior under `QT_CONFIG(thread)` vs non-thread builds.
- **Study notes**: Check binary configuration matrix; behavior changes significantly when threading disabled.

## `sources/desktop/qtbase/src/corelib/platform/wasm/qwasmlocalfileengine.cpp`
- **Purpose**: Implements a custom `QAbstractFileEngine` for browser-provided local files via `weblocalfile:` scheme.
- **Important symbols/config**:
  - Global singleton handler (`QWasmFileEngineHandler`) intentionally never destroyed.
  - Scheme constant: `"weblocalfile"`.
  - Maps synthetic URLs to either `qstdweb::File` (read-focused) or `FileSystemFileHandle` (read/write capable).
  - `QWasmFileEngine` delegates IO to `BlobIODevice` or `FileSystemFileIODevice`.
- **Dependencies**: `qwasmlocalfileengine_p.h`, Qt URL/file engine APIs, `qstdweb` wrappers.
- **Integration role**: Allows Qt file APIs to operate on browser-selected files and FS access handles transparently.
- **Risks**:
  - Permanent singleton + maps may accumulate stale entries if `removeFile` not used.
  - Many file operations stubbed as unsupported (`rename`, `mkdir`, etc.) which may surprise callers.
  - URL/path parsing assumes `/id/name` format.
- **Study notes**: Audit all producer/consumer paths of `addFile/removeFile`; verify lifecycle cleanup around dialog/file picker flows.

## `sources/desktop/qtbase/src/corelib/platform/wasm/qwasmlocalfileengine_p.h`
- **Purpose**: Private declarations for WASM file engine handler and engine implementation.
- **Important symbols/config**:
  - `QWasmFileEngineHandler` static API for scheme handling and file registration.
  - `QWasmFileEngine` full `QAbstractFileEngine` override surface.
- **Dependencies**: Qt private file engine API, `qstdweb_p.h`.
- **Integration role**: Contract enabling Qt’s file-engine plugin mechanism for web-local files.
- **Risks**:
  - Broad override surface increases maintenance burden; many ops intentionally no-op/false.
  - Handler stores live JS-backed handles in hash maps keyed by generated URL.
- **Study notes**: Compare unsupported methods with Qt callers that may expect POSIX-like semantics.

## `sources/desktop/qtbase/src/corelib/platform/wasm/qwasmsocket.cpp`
- **Purpose**: Bridges Emscripten socket callbacks to Qt `QSocketNotifier` and blocking wait semantics.
- **Important symbols/config**:
  - Global notifier/state maps: `g_socketNotifiers`, `g_socketState`.
  - Optional mutex guarding under `QT_CONFIG(thread)`.
  - Callback install/uninstall only when notifier map transitions empty/non-empty.
  - Async rebroadcast via `qwasmglobal::runAsync` to avoid deadlock during callback execution.
- **Dependencies**: `qwasmsocket_p.h`, `qwasmglobal_p.h`, Qt event loop/notifier, Emscripten socket callbacks, `ioctl(FIONREAD)`.
- **Integration role**: Core socket readiness integration for WASM event dispatcher.
- **Risks**:
  - Shared global state + async delivery can race under heavy socket churn.
  - `waitForSocketState` has subtle state transitions; logic bugs can cause missed wakeups.
  - Known Emscripten quirk for socket `0` close callback handled by guard.
- **Study notes**: Stress-test with concurrent reads/writes and disconnect storms; review readiness flag consumption logic carefully.

## `sources/desktop/qtbase/src/corelib/platform/wasm/qwasmsocket_p.h`
- **Purpose**: Private interface for WASM socket notifier/callback/state manager.
- **Important symbols/config**:
  - Static callback entry points (`socketError/open/message/close/...`).
  - `SocketReadyState` tracks waiter pointer and ready flags.
- **Dependencies**: `qeventdispatcher_wasm_p.h`, Qt socket notifier types, STL containers.
- **Integration role**: Declares coordination point between Emscripten callbacks and Qt dispatcher wait paths.
- **Risks**: Global static mutable state is sensitive to teardown order and thread-safety assumptions.
- **Study notes**: Verify all mutating paths are guarded consistently in threaded builds.

## `sources/desktop/qtbase/src/corelib/platform/wasm/qwasmsuspendresumecontrol.cpp`
- **Purpose**: Central asyncify/JSPI suspend-resume control and event dispatch bridge between JS events and C++ handlers.
- **Important symbols/config**:
  - JS module state `Module.qtSuspendResumeControl` (`resume`, `eventHandlers`, `pendingEvents`, `exclusiveEventHandler`).
  - `qtSuspendJs` (`EM_ASYNC_JS`) suspension primitive.
  - `qtRegisterEventHandlerJs` creates JS-side wrapper that queues events and resumes conditionally.
  - `sendPendingEvents()` applies optional filter and invokes C++ handlers.
  - Also defines `QWasmEventHandler`, `QWasmTimer`, `QWasmAnimationFrameMultiHandler`.
- **Dependencies**: `qwasmsuspendresumecontrol_p.h`, `qstdweb_p.h`, Qt static/application infra, Emscripten bind/val.
- **Integration role**: Critical runtime substrate for async browser APIs, event-driven wakeups, and RAF multiplexing.
- **Risks**:
  - Event cloning is “deep-shallow”; nested mutable references can leak JS object aliasing surprises.
  - Handler index generation (`static uint32_t i`) and global maps imply long-lived process state.
  - Exclusive suspend mode keyed to last handler index is order-sensitive.
- **Study notes**: Model event-flow states (suspended, unsuspended asyncify, non-asyncify) and verify pending-queue semantics in each state.

## `sources/desktop/qtbase/src/corelib/platform/wasm/qwasmsuspendresumecontrol_p.h`
- **Purpose**: Private declarations for suspend/resume controller, event handler RAII wrapper, timer wrapper, and animation-frame multiplexer.
- **Important symbols/config**:
  - `QWasmSuspendResumeControl` API: register/remove handlers, suspend variants, `sendPendingEvents`.
  - `QWasmEventHandler` RAII for `addEventListener/removeEventListener`.
  - `QWasmTimer` one-shot timeout abstraction.
  - `QWasmAnimationFrameMultiHandler` supports permanent animate + single-shot draw callback sets.
- **Dependencies**: Qt global/export macros, Emscripten `val`, STL `map`, chrono/function.
- **Integration role**: Header contract for most WASM event/timing subsystems.
- **Risks**:
  - Lifetime coupling: objects assume controller singleton still valid at destruction.
  - Move semantics in `QWasmEventHandler` must preserve unregister correctness.
- **Study notes**: Focus review on destructor safety during shutdown/static destruction phases.

