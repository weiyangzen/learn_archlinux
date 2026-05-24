# Research: sources/gaming/dxvk/src/util/util_fps_limiter.cpp

Source group: `group-017823-710938a81032`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/dxvk/src/util/meson.build`
- **Purpose:** Builds the `util` static library and exports it as `util_dep` for other DXVK targets.
- **Key config/symbols:** `util_src` explicitly lists utility sources (threading, env, logging, sync, SHA1, config, COM helpers); `static_library('util', ...)`; `declare_dependency(link_with: [util_lib])`.
- **Integration/risk/study notes:** Central build aggregation point; adding/removing util files must be mirrored here or link errors/missing symbols will occur.

### `sources/gaming/dxvk/src/util/thread.cpp`
- **Purpose:** Platform-specific implementation of `dxvk::thread` and `this_thread` helpers.
- **Key symbols:** Windows path wraps `CreateThread`, `WaitForSingleObjectEx`, priority mapping, `hardware_concurrency`; non-Windows path provides module-local thread IDs via `thread_local` + atomic counter.
- **Integration/risk/study notes:** `join()` enforces std::thread-like safety (no self-join); non-Windows `get_id()` is only unique per module instance (documented limitation relevant for lock ownership/debug tooling).

### `sources/gaming/dxvk/src/util/thread.h`
- **Purpose:** Cross-platform threading/sync abstraction used instead of raw STL primitives on Windows.
- **Key symbols:** `ThreadPriority`, Win32 `thread` wrapper + `ThreadData` refcounting, Win32-backed `mutex/shared_mutex/recursive_mutex/condition_variable`; non-Windows aliases to STL types.
- **Integration/risk/study notes:** Broadly used infrastructure; timed wait helpers appear to compute `now - time` where `time - now` is expected in `wait_until` paths (worth verifying for timeout correctness).

### `sources/gaming/dxvk/src/util/util_bit.h`
- **Purpose:** Bit operations, bit containers, CPU-specific intrinsics helpers, hashing/fixed-point/morton utilities.
- **Key symbols:** arch macros (`DXVK_ARCH_X86`, `DXVK_ARCH_ARM64`), `tzcnt/lzcnt/bsf/popcnt`, `bitset`, `bitvector`, `BitMask`, `fnv1a_*`, `encodeFixed/decodeFixed`, SIMD helpers `bclear/bcmpeq`.
- **Integration/risk/study notes:** Heavy low-level dependency across util/math/string; `bitvector::set` initializes `dword=0, bit=idx` instead of splitting index (likely indexing bug, unlike `get/flip`), high-priority for review/tests.

### `sources/gaming/dxvk/src/util/util_enum.h`
- **Purpose:** Macros to simplify enum stream operator switch blocks.
- **Key symbols:** `ENUM_NAME(name)`, `ENUM_DEFAULT(name)`.
- **Integration/risk/study notes:** Tiny convenience header; macro use can hide control flow and type assumptions (`int32_t` cast in default branch).

### `sources/gaming/dxvk/src/util/util_env.cpp`
- **Purpose:** Environment/process helpers (env vars, executable path/name, thread naming, directory creation).
- **Key symbols:** `getEnvVar`, `getExePath/getExeName/getExeBaseName`, `setThreadName`, `createDirectory`, `matchFileExtension`.
- **Integration/risk/study notes:** Cross-platform OS boundary; Linux `readlink` result is assigned to `size_t` without explicit error check (`-1` risk), and thread names are truncated to 15 chars (+NUL) by design.

### `sources/gaming/dxvk/src/util/util_env.h`
- **Purpose:** Public interface for process/environment utility functions.
- **Key symbols:** `PlatformDirSlash`, `is32BitHostPlatform()`, declarations for env/path/thread/directory APIs.
- **Integration/risk/study notes:** Common include for config/log/path code; API returns empty string for “unset” and “set empty”, so callers cannot distinguish those cases.

### `sources/gaming/dxvk/src/util/util_error.h`
- **Purpose:** Minimal DXVK error object carrying a message payload.
- **Key symbols:** `class DxvkError` with `message()`.
- **Integration/risk/study notes:** Not derived from `std::exception`; code using generic exception handlers may need explicit adaptation.

### `sources/gaming/dxvk/src/util/util_file.cpp`
- **Purpose:** Implements `util::File` via platform backends (`Win32File` or `StlFile`).
- **Key symbols:** `read/write/append/size/flush/status`, `CreateFileW` path on Windows, `std::fstream` path elsewhere.
- **Integration/risk/study notes:** Used by cache/config/shader I/O paths; interface is intentionally not thread-safe; Windows path uses explicit handle sharing/exclusive semantics unavailable in STL backend.

### `sources/gaming/dxvk/src/util/util_file.h`
- **Purpose:** File abstraction API and reference-counted backend interface.
- **Key symbols:** `FileFlag`/`FileFlags`, abstract `FileIface`, façade `File` with `Rc<FileIface>`.
- **Integration/risk/study notes:** Core I/O wrapper across project; `FileFlag` values are bit positions (not masks), relying on `Flags<T>` semantics.

### `sources/gaming/dxvk/src/util/util_flags.h`
- **Purpose:** Type-safe enum-bit flag container.
- **Key symbols:** `template<class T> class Flags`, `set/clr/any/all/test/raw`, bitwise operators.
- **Integration/risk/study notes:** Widely reused for option sets; no range checks on enum ordinal shifts, so invalid enum values can cause UB-like shifts.

### `sources/gaming/dxvk/src/util/util_flush.cpp`
- **Purpose:** Heuristic policy deciding when to flush GPU submissions.
- **Key symbols:** `GpuFlushTracker::considerFlush`, state fields for last flush/missed type, chunk/submission threshold logic.
- **Integration/risk/study notes:** Directly impacts latency vs throughput; heuristic mutates internal state during queries, so caller sequencing matters.

### `sources/gaming/dxvk/src/util/util_flush.h`
- **Purpose:** Defines flush heuristic enums/constants and `GpuFlushTracker` API.
- **Key symbols:** `GpuCostEstimate`, `GpuFlushType`, tracker methods `considerFlush/notifyFlush/getPendingType`.
- **Integration/risk/study notes:** Contract layer between command recording and submission scheduler; `GpuFlushType::None` must remain highest sentinel.

### `sources/gaming/dxvk/src/util/util_fps_limiter.cpp`
- **Purpose:** Runtime FPS limiter with optional refresh-rate heuristic gating.
- **Key symbols:** `setTargetFrameRate`, `delay`, `testRefreshHeuristic`, uses `Sleep::sleepUntil` and `high_resolution_clock`.
- **Integration/risk/study notes:** Affects pacing/jitter; negative interval mode enabling heuristic is non-obvious and worth tracing from caller configuration.

### `sources/gaming/dxvk/src/util/util_fps_limiter.h`
- **Purpose:** Interface/state for frame pacing control.
- **Key symbols:** target interval, next-frame timestamp, heuristic window fields, mutex-protected config.
- **Integration/risk/study notes:** Shared by presentation paths; timing state is partially unlocked in `delay()` by design, so only copied members are safe post-unlock.

### `sources/gaming/dxvk/src/util/util_gdi.cpp`
- **Purpose:** Provides D3DKMT call shims and fallback stubs.
- **Key symbols:** Non-Windows: warning stubs returning failure; Windows: lazy `GetProcAddress` wrappers for keyed mutex acquire/release.
- **Integration/risk/study notes:** Enables optional GDI/D3DKMT features under varying environments; non-Windows warning spam possible if called frequently.

### `sources/gaming/dxvk/src/util/util_gdi.h`
- **Purpose:** Declares D3DKMT structs/enums/function signatures (including undocumented runtime descriptors).
- **Key symbols:** many `D3DKMT_*` types, descriptor unions for DXGI/D3D9/D3D11/D3D12, exported function prototypes.
- **Integration/risk/study notes:** ABI-sensitive interoperability layer; struct layout/asserts are critical, and mismatches can break resource sharing/open paths.

### `sources/gaming/dxvk/src/util/util_lazy.h`
- **Purpose:** Lazy one-time object construction wrapper.
- **Key symbols:** `template<class T> class Lazy`, `get(args...)` with double-check locking pattern.
- **Integration/risk/study notes:** Useful for deferred heavy init; header uses `dxvk::mutex` but includes only `<mutex>` (depends on transitive inclusion of `thread.h`).

### `sources/gaming/dxvk/src/util/util_likely.h`
- **Purpose:** Branch prediction and force-inline macros.
- **Key symbols:** `likely`, `unlikely`, `force_inline` with GNU builtins fallback.
- **Integration/risk/study notes:** Tiny but pervasive performance annotation layer; macro semantics differ across compilers.

### `sources/gaming/dxvk/src/util/util_lru.h`
- **Purpose:** Simple LRU tracking container over `std::list` + index map.
- **Key symbols:** `lru_list<T>` with `insert/remove/touch` and least-recent iterators.
- **Integration/risk/study notes:** O(1)-ish updates by value key; header lacks `#pragma once`/include guards, so duplicate inclusion risk depends on include graph.

### `sources/gaming/dxvk/src/util/util_luid.cpp`
- **Purpose:** Adapter-index to LUID mapping, with synthetic LUID generation off Windows.
- **Key symbols:** `GetAdapterLUID`, static mutex/vector cache, fallback `AllocateLocallyUniqueId`.
- **Integration/risk/study notes:** Module-local identity mapping for adapter interop; logs each allocated LUID, which may be noisy in multi-adapter scenarios.

### `sources/gaming/dxvk/src/util/util_luid.h`
- **Purpose:** Declaration for adapter LUID retrieval helper.
- **Key symbols:** `LUID GetAdapterLUID(UINT Adapter)`.
- **Integration/risk/study notes:** Documented module-local reliability caveat is important for cross-module handle sharing assumptions; no include guard present.

### `sources/gaming/dxvk/src/util/util_math.h`
- **Purpose:** Small math helpers/constants.
- **Key symbols:** `CACHE_LINE_SIZE`, `pi`, `clamp`, `align`, `alignDown`, `fclamp`, `divCeil`.
- **Integration/risk/study notes:** Foundational utility used by bit/vector code; `align` assumes power-of-two style masking behavior.

### `sources/gaming/dxvk/src/util/util_matrix.cpp`
- **Purpose:** `Matrix4` arithmetic, determinant/inverse/transpose, stream output.
- **Key symbols:** overloaded operators, `determinant`, `inverse`, `hadamardProduct`.
- **Integration/risk/study notes:** Core math for transforms/shader data prep; `inverse` returns original matrix when determinant is near-zero, which is a deliberate fallback callers must tolerate.

### `sources/gaming/dxvk/src/util/util_matrix.h`
- **Purpose:** `Matrix4` type definition and API.
- **Key symbols:** identity/scalar constructors, operators, free functions (`transpose/determinant/inverse`), `Vector4 data[4]`.
- **Integration/risk/study notes:** Depends on `util_vector`; fixed 4x4 layout asserted for ABI/packing expectations.

### `sources/gaming/dxvk/src/util/util_misc.h`
- **Purpose:** Misc helpers for D3D color decode, refresh timing math, RAII bool flag.
- **Key symbols:** `DecodeD3DCOLOR`, `computeRefreshPeriod`, `computeRefreshCount`, `scoped_bool`.
- **Integration/risk/study notes:** Useful in presentation/timing code; header uses chrono types without explicitly including `<chrono>` (transitive-include reliance).

### `sources/gaming/dxvk/src/util/util_ratio.h`
- **Purpose:** Lightweight normalized ratio type with parsing from `"num:denom"`.
- **Key symbols:** `Ratio<T>`, `set()` via `std::gcd`, relational operators using cross-multiplication.
- **Integration/risk/study notes:** Suitable for refresh/aspect style comparisons; cross-multiplication may overflow for large integral `T`; header has no include guard.

### `sources/gaming/dxvk/src/util/util_shared_res.cpp`
- **Purpose:** Shared GPU resource handle open/metadata IOCTL helpers.
- **Key symbols:** `openKmtHandle`, `setSharedMetadata`, `getSharedMetadata`; Windows `DeviceIoControl` codes, non-Windows warning stubs.
- **Integration/risk/study notes:** Bridges user mode to `\\.\SharedGpuResource`; tightly platform/driver dependent and failure-prone outside supported stacks.

### `sources/gaming/dxvk/src/util/util_shared_res.h`
- **Purpose:** Public shared-resource helper declarations and metadata struct.
- **Key symbols:** `DxvkSharedTextureMetadata` fields mirroring D3D11 texture descriptors.
- **Integration/risk/study notes:** Data contract for metadata exchange; struct compatibility must remain stable across producer/consumer boundaries.

### `sources/gaming/dxvk/src/util/util_singleton.h`
- **Purpose:** Reference-counted singleton lifecycle helper.
- **Key symbols:** `Singleton<T>::acquire/release`, `m_useCount`, `Rc<T> m_object`, mutex serialization.
- **Integration/risk/study notes:** Lifetime tied to balanced acquire/release calls; misuse can leak instance or drop it prematurely.

### `sources/gaming/dxvk/src/util/util_sleep.cpp`
- **Purpose:** High-accuracy sleep implementation combining OS sleep + busy-wait.
- **Key symbols:** singleton `Sleep::s_instance`, Windows `NtDelayExecution`/timer resolution setup, adaptive `m_sleepThreshold`.
- **Integration/risk/study notes:** Central to frame pacing and stalls; tradeoff intentionally spends CPU in tail spin for timing precision.

### `sources/gaming/dxvk/src/util/util_sleep.h`
- **Purpose:** Public API for precise sleeping relative to `high_resolution_clock`.
- **Key symbols:** `sleepFor`, `sleepUntil`, platform-specific `TimerDuration` typedef and Windows NT proc typedefs.
- **Integration/risk/study notes:** Cross-platform timing abstraction consumed by FPS limiter and likely submission pacing paths.

### `sources/gaming/dxvk/src/util/util_small_vector.h`
- **Purpose:** `small_vector` with embedded storage and allocator-aware growth/move/copy.
- **Key symbols:** `SmallVectorState` specializations, `small_vector<T,N,Allocator>`, embedded-vs-heap storage union, manual lifetime management.
- **Integration/risk/study notes:** Performance-sensitive container alternative to `std::vector`; correctness depends on careful move/destroy sequencing (good candidate for fuzz/unit tests with non-trivial `T`).

### `sources/gaming/dxvk/src/util/util_string.cpp`
- **Purpose:** Unicode decode/encode primitives plus UTF transcoding helpers.
- **Key symbols:** `decodeTypedChar`/`encodeTypedChar` for 8/16/32-bit units, `fromws`, `tows`.
- **Integration/risk/study notes:** Fundamental for Win32/path/log conversions; invalid sequences degrade to `'?'`, so callers should not assume strict validation.

### `sources/gaming/dxvk/src/util/util_string.h`
- **Purpose:** String utility API/templates for transcoding, formatting, splitting, comparisons.
- **Key symbols:** `transcodeString`, `decodeChar/encodeChar`, `format`, `split`, case-insensitive helpers, `path_string/topath`.
- **Integration/risk/study notes:** Broad dependency across util and platform code; template-heavy header affects compile times and is central to encoding correctness.

### `sources/gaming/dxvk/src/util/util_time.h`
- **Purpose:** Unified high-resolution timing abstraction.
- **Key symbols:** Windows custom `high_resolution_clock` using QPC; non-Windows derives from `std::chrono::high_resolution_clock` with counter/frequency helpers.
- **Integration/risk/study notes:** Forms timing base for sleep/fps/heuristics; conversion logic on Windows avoids precision loss by splitting whole/part operations.

### `sources/gaming/dxvk/src/util/util_vector.h`
- **Purpose:** Generic 4D vector math type and helpers.
- **Key symbols:** `Vector4Base<T>`, arithmetic ops, `dot/length/normalize`, aliases `Vector4`/`Vector4i`, `replaceNaN`.
- **Integration/risk/study notes:** Core math primitive for matrices and shader data paths; SIMD path in `replaceNaN` is x86-specific, scalar fallback elsewhere.

### `sources/gaming/dxvk/src/util/util_version.h`
- **Purpose:** Encodes/compares version triples in packed 64-bit form.
- **Key symbols:** `Version(major,minor,patch)`, comparators, `toString`, truthy conversion.
- **Integration/risk/study notes:** Useful for driver/API feature gating; packing gives fast compares but assumes 24-bit minor/patch limits.

### `sources/gaming/dxvk/src/util/util_win32_compat.h`
- **Purpose:** Unix-side compatibility shims for selected Win32 APIs.
- **Key symbols:** wrappers for `LoadLibraryA/GetProcAddress/FreeLibrary` via `dl*`, many stubbed APIs logging warnings and returning failure.
- **Integration/risk/study notes:** Keeps shared code compilable under Unix/Wine-like builds; many functions are intentionally unimplemented, so runtime callers must handle failure paths robustly.

