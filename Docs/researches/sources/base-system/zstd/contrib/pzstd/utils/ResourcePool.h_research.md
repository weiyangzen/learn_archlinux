# Research: sources/base-system/zstd/contrib/pzstd/utils/ResourcePool.h

Source group: `group-009572-ca4cb4c1279d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/zstd/contrib/pzstd/utils/BUCK`
- **Purpose:** Declares Buck `cxx_library` targets for pzstd utility headers and a roll-up `utils` target.
- **Important symbols/configuration:** `header_namespace='utils'`, `visibility=['PUBLIC']`, per-header library split (`buffer`, `range`, `thread_pool`, etc.), aggregate `utils` target depending on all subtargets.
- **Dependencies:** Encodes internal layering: `range -> likely`, `buffer -> range`, `work_queue -> buffer`, `thread_pool -> work_queue`, `file_system -> range`.
- **Integration role:** Build graph enforces modular reuse and lets other targets link only needed utility pieces or all via `:utils`.
- **Risks:** Header-only targets can hide transitive include coupling; mismatch between Buck deps and actual `#include`s can cause non-Buck build portability issues.
- **Study notes:** Dependency chain implies concurrency components (`ThreadPool`, `WorkQueue`) are intentionally built on buffer/range primitives.

## FILE: `sources/base-system/zstd/contrib/pzstd/utils/Buffer.h`
- **Purpose:** Shared-ownership byte buffer slice type; supports splitting one allocation into multiple logical chunks.
- **Important symbols/configuration:** `class Buffer`, `std::shared_ptr<unsigned char> buffer_`, `MutableByteRange range_`, `splitAt`, `advance`, `subtract`, `range()` overloads.
- **Dependencies:** `utils/Range.h`; STL memory/size types.
- **Integration role:** Core transport unit for queued/compressed data paths; allows zero-copy sub-slicing while retaining lifetime safety.
- **Risks:** Bounds errors throw from `Range`; shared mutable underlying memory can cause aliasing/data-race hazards if same backing memory is touched across threads.
- **Study notes:** `splitAt` mutates original buffer and returns prefix view; ownership is by shared pointer, not copy of bytes.

## FILE: `sources/base-system/zstd/contrib/pzstd/utils/FileSystem.h`
- **Purpose:** Minimal `std::filesystem`-like helpers using POSIX/CRT `stat`.
- **Important symbols/configuration:** `file_status` typedef (`stat`/`_stat64`), `status`, `is_regular_file`, `is_directory`, `file_size`; error reporting via `std::error_code`.
- **Dependencies:** `Portability.h`, `Range.h` (`StringPiece`), `<sys/stat.h>`, `errno`.
- **Integration role:** Lightweight cross-platform file metadata checks for pzstd code without requiring full C++17 filesystem.
- **Risks:** Uses `path.data()` expecting null-terminated input; `StringPiece` can represent non-null-terminated slices. `file_size` returns sentinel max on error/non-regular files and relies on caller checking `ec`.
- **Study notes:** Windows path handling is intentionally limited to `_stat64` parity behavior.

## FILE: `sources/base-system/zstd/contrib/pzstd/utils/Likely.h`
- **Purpose:** Branch prediction macros.
- **Important symbols/configuration:** `LIKELY(x)`, `UNLIKELY(x)`, GCC builtin path vs fallback no-op macros; explicit `#undef` before redefine.
- **Dependencies:** Compiler builtins only.
- **Integration role:** Used by bounds checks in utility primitives (`Range`) to bias fast path.
- **Risks:** Macro-based hints can evaluate expressions once here, but still macro semantics (no type safety, namespace pollution).
- **Study notes:** Portable fallback ensures behavior correctness without optimization hints.

## FILE: `sources/base-system/zstd/contrib/pzstd/utils/Portability.h`
- **Purpose:** Small compatibility shim.
- **Important symbols/configuration:** `#undef min` / `#undef max` after including `<algorithm>`.
- **Dependencies:** Standard `<algorithm>`.
- **Integration role:** Prevents Windows macro collisions so std min/max calls compile reliably in shared headers.
- **Risks:** Undefining macros globally in include order-sensitive builds can have side effects for code expecting those macros.
- **Study notes:** This is intentionally narrow and should be included early in utility headers.

## FILE: `sources/base-system/zstd/contrib/pzstd/utils/Range.h`
- **Purpose:** Lightweight `folly::Range`-style iterator pair wrapper with slicing and bounds-checked mutation.
- **Important symbols/configuration:** `template<class Iter> class Range`, implicit constructors from C strings and `std::string`, `advance`, `subtract`, `subpiece`; aliases `ByteRange`, `MutableByteRange`, `StringPiece`.
- **Dependencies:** `Likely.h`, `Portability.h`, STL type traits/strings/exceptions.
- **Integration role:** Fundamental span-like type used across utils (buffers, filesystem path arguments).
- **Risks:** Assumes random-access iterator semantics (`e_ - b_`, `b_ + n`); implicit conversions from string pointers can hide lifetime/null-termination issues; exceptions on bounds violations must be tolerated by callers.
- **Study notes:** `StringPiece` here is non-owning and not guaranteed null-terminated despite filesystem usage expecting C-string semantics.

## FILE: `sources/base-system/zstd/contrib/pzstd/utils/ResourcePool.h`
- **Purpose:** Thread-safe unbounded object pool returning RAII handles that recycle resources.
- **Important symbols/configuration:** `ResourcePool<T>`, `Factory`, `Free`, `UniquePtr` with custom `Deleter`, internal `resources_` vector, `inUse_` counter with assertions.
- **Dependencies:** `<mutex>`, `<vector>`, `<functional>`, `<memory>`, `<cassert>`.
- **Integration role:** Reuses expensive mutable resources across tasks/threads while keeping acquisition API simple (`get()`).
- **Risks:** Lifetime contract is strict: pool must outlive all `UniquePtr`s; destructor relies on `assert(inUse_==0)` (debug-only), so misuse can become UB in release builds.
- **Study notes:** `factory_` may return null; null handles are tracked as “in use” until deleter runs.

## FILE: `sources/base-system/zstd/contrib/pzstd/utils/ScopeGuard.h`
- **Purpose:** Dismissible scope-exit cleanup helper.
- **Important symbols/configuration:** `template<class Function> class ScopeGuard`, `dismiss()`, destructor executes callable unless dismissed; `makeScopeGuard`.
- **Dependencies:** `<utility>`.
- **Integration role:** Provides local rollback/cleanup patterns without heavier dependencies.
- **Risks:** Destructor is `noexcept` but invokes user callable directly; throwing callable would terminate. Copy/move semantics are implicit and may cause accidental multiple guards depending on use style.
- **Study notes:** Prefer non-throwing cleanup lambdas and careful ownership when returning/assigning guards.

## FILE: `sources/base-system/zstd/contrib/pzstd/utils/ThreadPool.h`
- **Purpose:** Fixed-size FIFO worker pool executing `std::function<void()>` tasks from a shared queue.
- **Important symbols/configuration:** `threads_`, `WorkQueue<std::function<void()>> tasks_`, constructor spawns worker loop `while (tasks_.pop(task)) task();`, destructor calls `tasks_.finish()` then joins.
- **Dependencies:** `WorkQueue.h`, `<thread>`, `<functional>`, `<vector>`.
- **Integration role:** Concurrency primitive for pzstd parallel stages; delegates shutdown signaling to `WorkQueue`.
- **Risks:** `task()` exceptions in worker threads can call `std::terminate`; accepts only copyable callables (`std::function`), limiting move-only captures.
- **Study notes:** Destruction drains already-queued tasks because workers keep popping until queue empty and finished.

## FILE: `sources/base-system/zstd/contrib/pzstd/utils/WorkQueue.h`
- **Purpose:** Thread-safe queue with optional bounded capacity and completion signaling; plus `BufferWorkQueue` with byte-count tracking.
- **Important symbols/configuration:** `WorkQueue<T>::push/pop/setMaxSize/finish/waitUntilFinished`, condition variables (`readerCv_`, `writerCv_`, `finishCv_`), `done_`, `maxSize_`; `BufferWorkQueue` wraps `WorkQueue<Buffer>` with atomic `size_`.
- **Dependencies:** `Buffer.h`, concurrency primitives (`mutex`, `condition_variable`, `atomic`, `queue`).
- **Integration role:** Backbone synchronization primitive used by `ThreadPool` and likely producer/consumer compression pipelines.
- **Risks:** `BufferWorkQueue::push` increments `size_` before checking if underlying `push` succeeds; if queue already finished, byte counter can become inaccurate. `finish()` is one-way and semantically conflates producer-stop and consumer-stop cases.
- **Study notes:** `waitUntilFinished()` only waits for `done_`, not queue drain; callers needing “all work processed” must enforce stronger protocol externally.

