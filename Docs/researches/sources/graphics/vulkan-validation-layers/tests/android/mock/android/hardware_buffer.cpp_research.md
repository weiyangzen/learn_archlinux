# Research: sources/graphics/vulkan-validation-layers/tests/android/mock/android/hardware_buffer.cpp

Source group: `group-022095-6a852ac5b2d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/vulkan-validation-layers/tests/android/mock/android/api-level.h`
- **Purpose:** Mock Android API level macros for non-Android/unit-test builds so code gated on `__ANDROID_API__` compiles predictably.
- **Important symbols/configuration:**  
  - `__ANDROID_API_FUTURE__ = 10000`  
  - Fallback: if `__ANDROID_API__` is undefined, set it to future value.  
  - Version constants: `__ANDROID_API_O__` (26) through `__ANDROID_API_U__` (34), with gaps matching Android naming history.
- **Dependencies:** Preprocessor-only; no includes.
- **Integration role:** Lets Vulkan validation layer tests emulate Android platform-version checks without pulling real NDK headers.
- **Risks:** Defaulting to a very high API level may enable code paths that would be unavailable on real older devices; can hide backward-compatibility issues.
- **Study notes:** This is compatibility scaffolding, not authoritative platform metadata.

### `sources/graphics/vulkan-validation-layers/tests/android/mock/android/hardware_buffer.cpp`
- **Purpose:** Minimal in-process mock implementation of `AHardwareBuffer` allocate/release/describe APIs.
- **Important symbols/configuration:**  
  - Internal `struct AHardwareBuffer { AHardwareBuffer_Desc desc; }`.  
  - Single global instance `kAHB`; all allocations return `kpAHB`.  
  - `AHardwareBuffer_allocate` copies input desc and returns success (`0`).  
  - `AHardwareBuffer_release` is a no-op.  
  - `AHardwareBuffer_describe` copies stored descriptor out.
- **Dependencies:** Includes local mock header `hardware_buffer.h`.
- **Integration role:** Provides link-time/runtime substitute for Android hardware buffer APIs in tests and layer code paths.
- **Risks:** Global singleton means no true multi-buffer semantics, no lifetime enforcement, no allocation failures, and likely non-thread-safe behavior; tests may pass despite real-world resource-management bugs.
- **Study notes:** Comment indicates both “test and layer” may include this, so state is intentionally centralized in the mock object.

### `sources/graphics/vulkan-validation-layers/tests/android/mock/android/hardware_buffer.h`
- **Purpose:** Header-only Android `AHardwareBuffer` API surface mock for compilation against expected enums/types/function signatures.
- **Important symbols/configuration:**  
  - `AHardwareBuffer_Format` enum with common color/depth/YUV formats plus values noted as post-NDK-25 additions (`R16_UINT`, `R16G16_UINT`, `R10G10B10A10_UNORM`).  
  - `AHardwareBuffer_UsageFlags` bitmask constants including CPU/GPU/protected/video/front-buffer usage; includes post-NDK-25 `AHARDWAREBUFFER_USAGE_FRONT_BUFFER`.  
  - `AHardwareBuffer_Desc` layout fields (`width/height/layers/format/usage/stride/rfu0/rfu1`).  
  - Opaque `AHardwareBuffer` forward declaration and API prototypes for allocate/release/describe.
- **Dependencies:** `<stdint.h>` only.
- **Integration role:** Replaces Android NDK header dependency in validation-layer tests while preserving expected constants and signatures.
- **Risks:** API surface is partial; missing functions/types from full NDK could break future test additions. Nullability annotations (`_Nonnull`, `_Nullable`) depend on compiler/environment tolerance.
- **Study notes:** Numeric enum values are important for behavior parity with Vulkan-AHB interop logic in tests.

### `sources/graphics/vulkan-validation-layers/tests/android/mock/android/log.h`
- **Purpose:** Lightweight mock of Android logging API to satisfy compile/link requirements.
- **Important symbols/configuration:**  
  - `android_LogPriority` enum values from `ANDROID_LOG_UNKNOWN` through `ANDROID_LOG_SILENT`.  
  - `static int __android_log_print(...)` stub always returns `0`.
- **Dependencies:** None.
- **Integration role:** Allows code using Android log macros/functions to compile in host test environments without `liblog`.
- **Risks:** Logs are discarded, so tests cannot validate logging behavior or inspect runtime diagnostics through this path.
- **Study notes:** `static` function in header creates per-translation-unit copies; acceptable for test stubs, but not a drop-in production replacement.

### `sources/graphics/vulkan-validation-layers/tests/android/mock/android/ndk-version.h`
- **Purpose:** Mock NDK version macros for conditional compilation paths that inspect NDK version/build metadata.
- **Important symbols/configuration:**  
  - `__ANDROID_NDK__ = 1`  
  - `__NDK_MAJOR__ = 25`, `__NDK_MINOR__ = 1`, `__NDK_BETA__ = 0`, `__NDK_BUILD__ = 8937393`, `__NDK_CANARY__ = 0`.
- **Dependencies:** Preprocessor-only.
- **Integration role:** Stabilizes version-gated test/layer code when real NDK headers are unavailable.
- **Risks:** Hardcoded version can drift from actual toolchains and mask incompatibilities across newer/older NDKs.
- **Study notes:** Pairs with other mock Android headers to emulate a coherent baseline environment (here: NDK 25.1).

