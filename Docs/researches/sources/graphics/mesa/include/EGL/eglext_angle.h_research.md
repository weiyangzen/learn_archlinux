# Research: sources/graphics/mesa/include/EGL/eglext_angle.h

Source group: `group-020640-d70bcb365b32`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/include/EGL/egl.h`

- **Purpose**
  - Core EGL API header (versions 1.0–1.5): defines base types, constants, function-pointer typedefs, and optional direct prototypes.
  - Generated from Khronos registry (`Generated on date 20231215`), so it is spec-aligned rather than hand-maintained.

- **Important symbols/configuration**
  - Version gates: `EGL_VERSION_1_0` … `EGL_VERSION_1_5`.
  - ABI-related types: `EGLDisplay`, `EGLContext`, `EGLSurface`, `EGLConfig`, `EGLBoolean`, `EGLenum`, `EGLAttrib`, `EGLTime`, `EGLImage`, `EGLSync`.
  - Prototype control: `EGL_EGL_PROTOTYPES` (defaults to `1` here) toggles declarations like `eglInitialize`, `eglCreateContext`, `eglGetProcAddress`.
  - Sentinel handles/macros: `EGL_NO_DISPLAY`, `EGL_NO_CONTEXT`, `EGL_NO_SURFACE`, `EGL_NO_SYNC`, `EGL_NO_IMAGE`, `EGL_FOREVER`.

- **Dependencies**
  - Includes `EGL/eglplatform.h` and `KHR/khrplatform.h` (indirectly and directly).
  - Relies on platform-defined calling convention and native handle types from `eglplatform.h`.

- **Integration role**
  - Foundational contract for all EGL consumer code in Mesa/clients.
  - `PFN*PROC` typedefs enable runtime extension loading through `eglGetProcAddress`.

- **Risks**
  - Compile/runtime mismatch if `EGL_EGL_PROTOTYPES` policy differs across translation units.
  - ABI sensitivity: wrong `EGLint`/native type assumptions break interop.
  - Opaque handle typing (`void *`) limits compile-time safety.

- **Study notes**
  - Read by version blocks to see API evolution (1.0 setup, 1.2 API binding, 1.5 sync/image/platform APIs).
  - Treat this as generated source of truth; avoid manual edits.

---

## `sources/graphics/mesa/include/EGL/eglext.h`

- **Purpose**
  - Extension catalog header for EGL: declares extension tokens and extension entrypoints (`KHR`, `EXT`, `ANDROID`, `ANGLE`, `MESA`, `NV`, etc.).
  - Complements `egl.h` by exposing non-core functionality.

- **Important symbols/configuration**
  - Header revision macro: `EGL_EGLEXT_VERSION 20231215`.
  - Extension presence macros: `#ifndef EGL_<vendor>_<name>`.
  - Prototype gate: `EGL_EGLEXT_PROTOTYPES`.
  - Many APIs are further gated by capability macros like `KHRONOS_SUPPORT_INT64` and prerequisite extension macros (for example `#ifdef EGL_KHR_stream`).

- **Dependencies**
  - Includes `EGL/eglplatform.h`; assumes base EGL types (`EGLDisplay`, `EGLAttrib`, `EGLSync`, etc.) from `egl.h`/platform headers.
  - Uses Khronos integer/time typedefs (`khronos_uint64_t`, `khronos_utime_nanoseconds_t`, etc.).

- **Integration role**
  - Primary compile-time surface for enabling optional features (dma-buf import, platform display variants, device enumeration, stream/sync ecosystems, HDR/colorspace metadata).
  - Defines `PFN*PROC` signatures used with `eglGetProcAddress` for dynamic loading.

- **Risks**
  - Very large namespace: token/value collisions and near-duplicate APIs across vendors (`KHR` vs `EXT` vs vendor aliases) can confuse feature detection.
  - Availability is runtime-dependent even if compile-time symbols exist; incorrect assumptions lead to null proc usage.
  - Preprocessor-gated declarations can disappear unexpectedly if prerequisite macros are unset.

- **Study notes**
  - Group extensions by subsystem when reading: platform/device, image/buffer import/export, sync, stream, color/HDR.
  - For each used symbol, confirm both compile-time macro and runtime extension string/proc address checks.

---

## `sources/graphics/mesa/include/EGL/eglext_angle.h`

- **Purpose**
  - ANGLE-specific extension additions/overrides intended to be included via patched `eglext.h`.
  - Defines ANGLE/CHROMIUM tokens and entrypoints for backend/platform control and advanced interop.

- **Important symbols/configuration**
  - Platform/backend selection: `EGL_PLATFORM_ANGLE_*`, `EGL_PLATFORM_ANGLE_TYPE_*` (D3D, OpenGL, Vulkan, Metal, Null), device-type selectors.
  - Context/surface behavior toggles: robustness/resource init, WebGL compatibility, power preference, feature control, swap controls.
  - Interop APIs: D3D texture stream producer, Vulkan image export, external context acquire/release.
  - Uses `EGL_EGLEXT_PROTOTYPES` for function prototypes.

- **Dependencies**
  - Depends on base EGL/eglext types/macros (`EGLDisplay`, `EGLAttrib`, `EGLImage`, `EGLSync`, `EGLDeviceEXT`, `EGLStreamKHR`).
  - Coupled to ANGLE’s patched include flow (not normally directly included per comment).

- **Integration role**
  - Exposes knobs for selecting/rendering through ANGLE backends and for platform-specific optimization/debug/control paths.

- **Risks**
  - Header quality issues visible in this snapshot: inconsistent guard patterns (some macros defined without `1`), potential token reuse conflicts, and at least one apparent typo (`EGL_ANGLE_metal_hared_event_sync`).
  - ANGLE-specific enums can overlap conceptually with generic EGL extension enums; feature checks must be strict.

- **Study notes**
  - Track by theme: backend selection, context creation flags, cache/feature/power APIs, interop/export APIs.
  - Validate against ANGLE runtime extension strings before use.

---

## `sources/graphics/mesa/include/EGL/eglmesaext.h`

- **Purpose**
  - Mesa-local compatibility/extension shim header with small non-Khronos additions and legacy typedef support.

- **Important symbols/configuration**
  - Legacy type alias retained for compatibility: `PFNEGLSWAPBUFFERSREGIONNOK` (non-standard name).
  - Mesa extension token: `EGL_MESA_configless_context` with `EGL_NO_CONFIG_MESA`.
  - DRM format additions under `EGL_MESA_drm_image_formats`.

- **Dependencies**
  - Includes `EGL/eglplatform.h`; relies on base EGL scalar/handle types/macros.

- **Integration role**
  - Bridges historical API naming and Mesa-specific extension constants for consumers built against older/nonstandard expectations.

- **Risks**
  - Potential confusion between Mesa-specific and Khronos-standard equivalents.
  - Legacy typedef can hide portability issues if code assumes it exists everywhere.

- **Study notes**
  - Treat as compatibility layer; prefer standard `eglext.h` symbols in new code unless Mesa-specific behavior is required.

---

## `sources/graphics/mesa/include/EGL/eglplatform.h`

- **Purpose**
  - Platform abstraction layer for EGL: defines calling-convention macros and native display/window/pixmap type mappings per OS/window system.

- **Important symbols/configuration**
  - API macro plumbing: `EGLAPI`, `EGLAPIENTRY`, `EGLAPIENTRYP`.
  - Platform selection cascade (`EGL_NO_PLATFORM_SPECIFIC_TYPES`, `_WIN32`, `WL_EGL_PLATFORM`, `__GBM__`, `USE_X11`, `__ANDROID__`, etc.) sets `EGLNativeDisplayType`, `EGLNativePixmapType`, `EGLNativeWindowType`.
  - Core scalar and cast helpers: `EGLint` (`khronos_int32_t`), `EGL_CAST`.

- **Dependencies**
  - Requires `KHR/khrplatform.h`.
  - Pulls platform headers conditionally (`windows.h`, `X11/Xlib.h`, `kernel/image.h`, etc.).

- **Integration role**
  - ABI-defining foundation for `egl.h`/`eglext.h`; all EGL handle/prototype correctness depends on these typedefs and calling conventions.

- **Risks**
  - Wrong compile-time platform macro path yields ABI/type mismatch (hard-to-debug crashes).
  - `#error "Platform not recognized"` can break exotic builds unless a fallback macro path is provided.
  - Native type differences across paths affect binary compatibility across modules.

- **Study notes**
  - For any target, first confirm which preprocessor branch is active.
  - Validate that all components in a build use identical platform macros to avoid ODR/ABI drift.

