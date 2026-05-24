# Research: sources/graphics/mesa/include/android_stub/android/hardware_buffer.h

Source group: `group-020649-79da329d704e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/include/android_stub/android/data_space.h`

- **Purpose**: Defines `ADataSpace` enum values for color/depth interpretation metadata (primaries, transfer function, numeric range, plus packed predefined combinations like `ADATASPACE_SRGB`, `ADATASPACE_BT2020_PQ`).
- **Important symbols/config**:
  - Bitfield masks: `ADATASPACE_STANDARD_MASK` (`<<16`), `ADATASPACE_TRANSFER_MASK` (`<<22`), `ADATASPACE_RANGE_MASK` (`<<27`).
  - Core families: `ADATASPACE_STANDARD_*`, `ADATASPACE_TRANSFER_*`, `ADATASPACE_RANGE_*`.
  - Precomposed constants: `ADATASPACE_SRGB`, `ADATASPACE_DISPLAY_P3`, `ADATASPACE_BT2020_*`, `ADATASPACE_DEPTH`, `ADATASPACE_DYNAMIC_DEPTH`.
  - Compatibility switch: `ADATASPACE_SKIP_LEGACY_DEFINES` controls legacy alias exposure (`STANDARD_*`, `TRANSFER_*`, `RANGE_*`).
- **Dependencies**: `<inttypes.h>`, `<stdint.h>`, `<sys/cdefs.h>`.
- **Integration role**: Shared contract used by native buffer/window APIs to tag buffer meaning, especially color pipeline correctness (SDR/HDR, RGB/YUV, limited/full range).
- **Risks**:
  - Mis-tagged dataspace causes visible color/gamma/range errors without compile-time failure.
  - Mixing raw numeric constants with bit-composition can break when assumptions differ across APIs.
  - Legacy aliases can create name ambiguity in mixed old/new code.
- **Study notes**:
  - Treat enum as packed metadata, not just flat IDs.
  - Validate callers set dataspace consistently with actual buffer encoding and consumer expectation.

---

### `sources/graphics/mesa/include/android_stub/android/hardware_buffer.h`

- **Purpose**: NDK-style API surface for `AHardwareBuffer` allocation, sharing, synchronization, CPU locking, and capability querying.
- **Important symbols/config**:
  - Formats: `AHardwareBuffer_Format` (`R8G8B8A8`, depth/stencil, YUV, `BLOB`, HDR-capable formats).
  - Usage flags: `AHardwareBuffer_UsageFlags` (CPU read/write masks, GPU sampled/framebuffer, protected, overlay, video encode, vendor bits).
  - Structs: `AHardwareBuffer_Desc`, `AHardwareBuffer_Plane`, `AHardwareBuffer_Planes`.
  - Lifecycle/API: `allocate/acquire/release/describe/lock/unlock/lockPlanes/isSupported/getId`.
  - API gating macros: `__INTRODUCED_IN(26/29/31)` indicate platform-level availability.
- **Dependencies**: `<android/rect.h>`, `<android/data_space.h>` (with `ADATASPACE_SKIP_LEGACY_DEFINES`), `<inttypes.h>`, `<sys/cdefs.h>`.
- **Integration role**: Central interop object across CPU, EGL/OpenGL, Vulkan, compositor, codecs, and cross-process transport (`sendHandleToUnixSocket`/`recvHandleFromUnixSocket`).
- **Risks**:
  - Invalid format/usage combinations are undefined behavior; must preflight with `AHardwareBuffer_isSupported`.
  - CPU lock rules are strict (single-layer requirement, usage compatibility, fence handling).
  - Protected content cannot be combined with CPU access flags.
  - Multi-planar handling requires plane-stride logic; assuming packed single-plane layout causes corruption.
- **Study notes**:
  - Keep a matrix of permitted `format × usage` for your target stack.
  - Treat fences and refcounting as mandatory correctness paths, not optional optimizations.

---

### `sources/graphics/mesa/include/android_stub/android/log.h`

- **Purpose**: Declares Android logging API (`liblog`) interfaces, priorities, buffers, loggability filtering, and customizable logger/abort hooks.
- **Important symbols/config**:
  - Priorities: `android_LogPriority` (`VERBOSE`..`FATAL`, plus control values).
  - Basic write APIs: `__android_log_write/print/vprint/assert`.
  - Buffer-targeted APIs: `__android_log_buf_write/buf_print`, `log_id_t`.
  - Extensible logging: `__android_log_message`, `__android_log_set_logger`, `__android_log_write_log_message`.
  - Policy controls: `__android_log_is_loggable(_len)`, `__android_log_set/get_minimum_priority`, `__android_log_set_default_tag`.
  - API level annotations include newer entries (`with_timestamp` at API 37).
- **Dependencies**: C std headers, `<sys/cdefs.h>`, `<sys/time.h>`, C linkage guards.
- **Integration role**: Common diagnostics surface for Android-compatible components; also supports host behavior via stderr logger fallback.
- **Risks**:
  - Excessive logging impacts performance and signal-to-noise.
  - `__android_log_assert` aborts process; misuse is high-impact.
  - API-level-gated symbols can break builds/runtime if used without compatibility guards.
- **Study notes**:
  - Separate high-frequency debug logging from production paths.
  - Prefer loggability checks before expensive message formatting.

---

### `sources/graphics/mesa/include/android_stub/android/native_window.h`

- **Purpose**: Defines `ANativeWindow` producer-side API for buffer queueing/display, geometry/format control, dataspace assignment, transform, and frame-rate hinting.
- **Important symbols/config**:
  - Types: `ANativeWindow`, `ANativeWindow_Buffer`, `ANativeWindow_LegacyFormat`.
  - Core buffer ops: `ANativeWindow_lock`, `ANativeWindow_unlockAndPost`, geometry setters/getters.
  - Presentation metadata: `ANativeWindow_setBuffersDataSpace/get*DataSpace`, transform enum.
  - Refresh behavior: `ANativeWindow_setFrameRate*`, compatibility + change strategy enums, `clearFrameRate`.
- **Dependencies**: `<android/data_space.h>`, `<android/hardware_buffer.h>`, `<android/rect.h>`, core C headers.
- **Integration role**: Connects rendering producers to consumers (Surface/compositor or other pipeline elements), with explicit controls for color semantics and timing intent.
- **Risks**:
  - Confusing buffer size vs on-screen size can produce scaling artifacts.
  - Wrong dataspace/format pairing yields color errors.
  - Dirty-rect misuse during lock/unlock can cause visual artifacts or wasted bandwidth.
  - Frame-rate hints are advisory; assuming deterministic refresh behavior is unsafe.
- **Study notes**:
  - Track API-level boundaries (26/28/30/31/34 additions).
  - Align `AHardwareBuffer` format/usage expectations with window consumer requirements.

---

### `sources/graphics/mesa/include/android_stub/android/rect.h`

- **Purpose**: Minimal rectangle type (`ARect`) shared by native activity/window APIs.
- **Important symbols/config**:
  - `struct ARect { left, top, right, bottom }` with inclusive/exclusive semantics implied by docs.
  - C++ `value_type` alias for integration convenience.
- **Dependencies**: `<stdint.h>`.
- **Integration role**: Passed to APIs like window lock and content-rect callbacks to describe dirty/content regions.
- **Risks**:
  - Invalid bounds (`left > right`, `top > bottom`) can break caller assumptions.
  - Off-by-one mistakes are easy when interpreting pixel coverage.
- **Study notes**:
  - Normalize rect construction and validation utilities in callers to avoid repeated coordinate bugs.

---

### `sources/graphics/mesa/include/android_stub/android/sync.h`

- **Purpose**: Legacy compatibility wrapper for Android sync fences, forwarding to newer NDK sync header while preserving old include path/API.
- **Important symbols/config**:
  - Includes `../ndk/sync.h`.
  - Retains legacy `int sync_wait(int fd, int timeout);`.
  - Header comments define migration intent (eventual collapse/rename).
- **Dependencies**: NDK sync header and `__BEGIN_DECLS/__END_DECLS` from included headers.
- **Integration role**: Stabilizes source compatibility during transition from old sync interface naming/location to NDK-defined interface.
- **Risks**:
  - Relying on legacy-only declarations may create future breakage as shim is reduced.
  - Fence timeout handling mistakes can cause deadlocks, stalls, or missed synchronization.
- **Study notes**:
  - Prefer APIs/types from `ndk/sync.h` for new code; keep include as `<android/sync.h>` per migration guidance.

