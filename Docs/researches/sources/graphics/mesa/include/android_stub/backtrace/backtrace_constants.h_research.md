# Research: sources/graphics/mesa/include/android_stub/backtrace/backtrace_constants.h

Source group: `group-020650-9aa96694b509`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/include/android_stub/backtrace/Backtrace.h`

- **Purpose**: Declares the core backtrace/unwinding interface and frame/error data structures. It is the main API surface for collecting stack frames and symbol info.
- **Important symbols/config**
  - `PRIPTR`, `word_t`: pointer-width formatting/type selection via `__LP64__`.
  - `BacktraceUnwindErrorCode` + `BacktraceUnwindError`: unwind failure taxonomy, with union payload for memory/register access failures.
  - `backtrace_frame_data_t`: per-frame data (`pc`, `rel_pc`, `sp`, `map`, function name/offset).
  - `Backtrace` class: factory `Create`, virtual `Unwind`, memory reads (`ReadWord`, `Read`), symbol resolution (`GetFunctionName*`), formatting, frame iteration/access, and skip-frame behavior.
  - `MAX_BACKTRACE_FRAMES` enforcement is referenced through error code (`BACKTRACE_UNWIND_ERROR_EXCEED_MAX_FRAMES_LIMIT`).
- **Dependencies**
  - Local headers: `backtrace_constants.h`, `BacktraceMap.h`.
  - Forward dependency on `unwindstack::Regs`.
  - STL: `std::string`, `std::vector`.
- **Integration role**: Defines the abstraction layer implementations must satisfy for local/remote process unwinding and map-assisted symbolization; `BacktraceMap` ownership/usage is part of this contract.
- **Risks**
  - Raw pointer ownership (`BacktraceMap*`, `map_shared_`) can be mismanaged by callers/implementations.
  - `skip_frames_` defaults `true`, which can hide internal frames and affect debugging expectations.
  - Error union payload is context-sensitive; misuse can misreport diagnostics.
- **Study notes**
  - Inspect concrete `Backtrace` subclasses and `Create` implementation to confirm platform behavior.
  - Verify where `error_` is set/reset across unwind paths.
  - Check demangling path in `GetFunctionName` vs `GetFunctionNameRaw`.

## `sources/graphics/mesa/include/android_stub/backtrace/BacktraceMap.h`

- **Purpose**: Declares process memory map abstraction used to resolve PCs to mapped regions, permissions, and (optionally) symbols.
- **Important symbols/config**
  - `PROT_DEVICE_MAP`, `PROT_JIT_SYMFILE_MAP`: extra map flags beyond standard `PROT_*`.
  - `backtrace_map_t`: map segment model (`start/end/offset/load_bias/flags/name`) with `Name()` helper.
  - `BacktraceMap::Create(pid, uncached)`, `Build()`, `FillIn(addr, map)`.
  - Permission helpers: `GetFlags`, `IsReadable/Writable/Executable`.
  - Iterator API with lazy `load_bias` calculation (`GetLoadBias` when sentinel `-1`).
  - Name-resolution tuning: `SetSuffixesToIgnore`, `SetResolveNames`.
  - `ScopedBacktraceMapIteratorLock`: RAII lock wrapper for iterator safety.
- **Dependencies**
  - OS memory-protection constants (`sys/mman.h`, or Win32 fallback defines).
  - STL containers (`deque`, `vector`, `string`, `memory`).
  - Forward dependency on `unwindstack::Memory`.
- **Integration role**: Serves as the map/symbol context for `Backtrace` unwind + frame enrichment, including permission checks and map name filtering.
- **Risks**
  - Iterator validity depends on external lock discipline; API documents this but does not enforce it.
  - Deprecated `std::iterator` inheritance may cause modern compiler warnings/portability issues.
  - `Create(..., uncached=true)` has explicit unsupported interaction with `Backtrace::Create()`.
- **Study notes**
  - Review `Build()` parsing logic for `/proc/<pid>/maps` equivalents and suffix-ignore behavior.
  - Confirm how and when `load_bias` is initialized to `-1` before lazy resolution.
  - Validate thread-safety guarantees in concrete implementations of `LockIterator/UnlockIterator`.

## `sources/graphics/mesa/include/android_stub/backtrace/backtrace_constants.h`

- **Purpose**: Defines shared unwind constants for process/thread targeting and frame limits.
- **Important symbols/config**
  - `BACKTRACE_CURRENT_PROCESS` = `-1`
  - `BACKTRACE_CURRENT_THREAD` = `-1`
  - `MAX_BACKTRACE_FRAMES` = `256`
- **Dependencies**: None beyond preprocessor use.
- **Integration role**: Provides sentinel values used by `Backtrace::Create` semantics and global cap for frame collection.
- **Risks**
  - Macro-based constants (not typed constants) can introduce type/namespace friction in C++ code.
  - Fixed frame cap may truncate deep stacks; callers must handle partial traces.
- **Study notes**
  - Track all uses of `MAX_BACKTRACE_FRAMES` to confirm truncation behavior and error reporting alignment (`BACKTRACE_UNWIND_ERROR_EXCEED_MAX_FRAMES_LIMIT`).

