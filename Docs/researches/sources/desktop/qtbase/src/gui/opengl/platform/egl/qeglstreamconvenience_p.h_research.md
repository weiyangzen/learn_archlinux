# Research: sources/desktop/qtbase/src/gui/opengl/platform/egl/qeglstreamconvenience_p.h

Source group: `group-014363-328eb8674f94`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/gui/opengl/platform/egl/qeglconvenience.cpp`

- **Purpose**
  - Utility layer for EGL config selection, format translation, extension checks, debug dumps, and Unix framebuffer-derived screen metrics.
- **Important symbols/config**
  - `q_createConfigAttributesFromFormat(...)`: maps `QSurfaceFormat` to EGL attribute list; normalizes `-1` to `0` to influence EGL config sorting behavior.
  - `q_reduceConfigAttributes(...)`: progressive fallback strategy (remove swap behavior, lower MSAA/depth/stencil/alpha constraints, etc.) when no config matches.
  - `QEglConfigChooser::chooseConfig()`: chooses config, then manually filters exact RGB/A channel sizes to avoid EGL’s “highest color depth first” bias.
  - `q_glFormatFromConfig(...)`: reconstructs `QSurfaceFormat` from EGL config; resolves renderable type with vendor-specific logic (notably NVIDIA desktop GL handling).
  - Unix helpers read env overrides: `QT_QPA_EGLFS_PHYSICAL_WIDTH/HEIGHT`, `QT_QPA_EGLFS_WIDTH/HEIGHT`, `QT_QPA_EGLFS_DEPTH`.
- **Dependencies**
  - EGL API (`eglChooseConfig`, `eglGetConfigAttrib`, `eglQueryString`), Qt GUI/Core (`QSurfaceFormat`, `QOpenGLContext`, env helpers), Linux fb ioctls under `Q_OS_LINUX`.
- **Integration role**
  - Core dependency for EGL platform context creation and pbuffer/offscreen setup (`qeglplatformcontext`, `qeglpbuffer`).
- **Risks**
  - Fallback mutates requested quality aggressively; can silently land on much lower fidelity configs.
  - Static cached framebuffer/screen values are process-global; first successful probe/override wins for later calls.
  - Vendor/path-specific renderable-type logic may behave differently across drivers.
- **Study notes**
  - Key design is “request broadly, then exact-filter manually” to counter EGL config sorting semantics.
  - Read alongside `QEGLPlatformContext::buildContextAttributes()` for full config+context negotiation flow.

---

### `sources/desktop/qtbase/src/gui/opengl/platform/egl/qeglconvenience_p.h`

- **Purpose**
  - Private declarations for EGL convenience functions and `QEglConfigChooser`.
- **Important symbols/config**
  - Exports config attribute creation/reduction, format<->config conversion, extension check, config print.
  - Declares Unix framebuffer helpers and chooser class knobs:
    - `setSurfaceType(...)`
    - `setIgnoreColorChannels(...)`
    - `filterConfig(...)` (virtual customization point).
- **Dependencies**
  - `QSurfaceFormat`, `QList`, `QSize`, private `qt_egl_p.h`.
- **Integration role**
  - Shared private interface consumed by EGL platform internals (`qeglplatformcontext`, `qeglpbuffer`, plugin code).
- **Risks**
  - Private header contract; unstable across Qt versions.
- **Study notes**
  - `QEglConfigChooser` encapsulates selection policy and is the main abstraction over raw `eglChooseConfig`.

---

### `sources/desktop/qtbase/src/gui/opengl/platform/egl/qeglpbuffer.cpp`

- **Purpose**
  - `QPlatformOffscreenSurface` implementation backed by EGL pbuffer, with surfaceless fast-path.
- **Important symbols/config**
  - `QEGLPbuffer` ctor:
    - Enables surfaceless mode if `EGL_KHR_surfaceless_context` exists and not blocked by `NoSurfaceless`.
    - Else selects `EGL_PBUFFER_BIT` config and creates pbuffer via `eglCreatePbufferSurface`.
  - `isValid()`: true if pbuffer exists or surfaceless supported.
- **Dependencies**
  - `QOffscreenSurface`, `QEGLPlatformContext::Flags`, `q_configFromGLFormat`, `q_glFormatFromConfig`.
- **Integration role**
  - Offscreen rendering target used by EGL context infrastructure and platform plugins.
- **Risks**
  - If surfaceless unavailable and pbuffer config/surface creation fails, offscreen surface is invalid.
- **Study notes**
  - Format is updated from actual chosen config only after successful pbuffer creation.

---

### `sources/desktop/qtbase/src/gui/opengl/platform/egl/qeglpbuffer_p.h`

- **Purpose**
  - Private class declaration for EGL offscreen pbuffer wrapper.
- **Important symbols/config**
  - `QEGLPbuffer` fields track chosen format, display, `EGLSurface`, and surfaceless capability.
  - Accessors: `format()`, `isValid()`, `pbuffer()`.
- **Dependencies**
  - QPA offscreen surface base and private EGL platform context flags.
- **Integration role**
  - Declared type instantiated by platform integrations implementing offscreen surfaces.
- **Risks**
  - Private API; no compatibility guarantees.
- **Study notes**
  - Minimal class: lifecycle + validity semantics only.

---

### `sources/desktop/qtbase/src/gui/opengl/platform/egl/qeglplatformcontext.cpp`

- **Purpose**
  - Main EGL-backed `QPlatformOpenGLContext` implementation: context creation, binding, swap, proc lookup, capability/format introspection, robustness handling.
- **Important symbols/config**
  - Constructor:
    - Chooses `EGLConfig`, resolves API (`OpenVG`/`OpenGL`/`OpenGLES`), builds attrs, creates context.
    - Retries without reset-notification and without sharing on failure.
    - Optional debug dump via `QT_QPA_EGLFS_DEBUG`.
  - `buildContextAttributes(...)`:
    - Uses `EGL_KHR_create_context` for version/profile/debug/fwd-compat flags.
    - Handles robustness (`ResetNotification`, `EGL_EXT_create_context_robustness`, `EGL_NV_robustness_video_memory_purge`).
    - Handles `ProtectedContent` extension fallback.
  - `updateFormatFromGL()`:
    - Temporarily makes context current (surfaceless preferred), queries GL version/profile/options/extensions, updates `m_format`.
  - `makeCurrent(...)`:
    - Checks graphics reset, avoids redundant `eglMakeCurrent`, applies swap interval (env override `QT_QPA_EGLFS_SWAPINTERVAL`).
  - `getProcAddress(...)`:
    - `eglGetProcAddress` then `dlsym`; non-dynamic fallback exposes large static GLES function map.
  - `checkGraphicsReset()`: invalidates context if robustness status indicates reset.
- **Dependencies**
  - EGL core/ext, Qt QPA context/surface types, GL symbols, optional `dlfcn`, `qeglconvenience`, `qeglpbuffer`.
- **Integration role**
  - Central bridge between Qt’s platform-agnostic OpenGL context API and platform EGL implementations.
- **Risks**
  - Many extension-conditional paths; behavior varies significantly by driver/stack.
  - Temporary-surface/context fallback logic is complex and failure-prone on unusual configs.
  - Proc-address fallback table is large/maintenance-heavy; stale mappings can break edge platforms.
- **Study notes**
  - Best read in execution order: ctor -> `buildContextAttributes` -> `initialize/updateFormatFromGL` -> `makeCurrent/swapBuffers`.
  - Key policy: maximize compatibility by iterative fallback rather than hard failure.

---

### `sources/desktop/qtbase/src/gui/opengl/platform/egl/qeglplatformcontext_p.h`

- **Purpose**
  - Private declaration of `QEGLPlatformContext`, including adoption helper and platform extension points.
- **Important symbols/config**
  - Inherits `QPlatformOpenGLContext` + native interface `QEGLContext`.
  - `Flag::NoSurfaceless` toggles surfaceless usage.
  - `createFrom<T>(...)` template adopts external EGL contexts if display matches.
  - Virtual extension points:
    - `eglSurfaceForPlatformSurface(...)` (required by subclasses)
    - temporary offscreen surface hooks
    - `runGLChecks()`.
- **Dependencies**
  - QPA window/context, private EGL and `QOpenGLContextPrivate`.
- **Integration role**
  - Base class platform plugins subclass to map native platform surfaces to EGL surfaces.
- **Risks**
  - Adoption path assumes caller-provided context/display coherence; mismatch is rejected.
- **Study notes**
  - Separation of concerns: generic EGL context mechanics here, native-surface mapping deferred to subclass.

---

### `sources/desktop/qtbase/src/gui/opengl/platform/egl/qeglstreamconvenience.cpp`

- **Purpose**
  - Runtime loader/prober for EGL Device/Output/Stream extension ecosystem.
- **Important symbols/config**
  - Constructor probes `EGL_NO_DISPLAY` extensions and loads device/platform-display entry points.
  - `initialize(EGLDisplay)` binds GLES API, loads stream/output function pointers, sets feature booleans.
  - Feature flags include stream producer/consumer variants, DRM output, cross-process FD, GL texture consumer.
- **Dependencies**
  - `eglQueryString`, `eglGetProcAddress`, extension function typedefs from private header.
- **Integration role**
  - Capability gate for codepaths that need EGLStream-based pipelines, especially driver-specific (e.g., NVIDIA ecosystems).
- **Risks**
  - Uses `strstr` for extension detection (substring matching risk vs exact token parsing).
  - `initialize` is one-shot; no re-probe behavior for display changes.
- **Study notes**
  - This file is discovery/plumbing only; actual stream lifecycle use is elsewhere.

---

### `sources/desktop/qtbase/src/gui/opengl/platform/egl/qeglstreamconvenience_p.h`

- **Purpose**
  - Private compatibility header for EGLDevice/EGLOutput/EGLStream APIs when system `eglext.h` is old.
- **Important symbols/config**
  - Defines missing EGL types/macros/typedefs conditionally (`EGLAttrib`, stream states, DRM constants, platform IDs, NV stream attrib APIs).
  - Declares `QEGLStreamConvenience` with loaded function pointers and support flags.
- **Dependencies**
  - Qt GUI global + private `qt_egl_p.h`.
- **Integration role**
  - Shields Qt internals from sysroot header drift; enables runtime extension use without build-time header freshness.
- **Risks**
  - Conditional local definitions must stay ABI/value-compatible with vendor EGL headers.
- **Study notes**
  - Primarily a portability shim plus loader state object.

---

### `sources/desktop/qtbase/src/gui/opengl/platform/egl/qt_egl_p.h`

- **Purpose**
  - Private EGL include/compat wrapper for Qt: platform macro shaping, X11 symbol hygiene, and safe cast helpers.
- **Important symbols/config**
  - Build-time toggles: `QT_EGL_NO_X11`, `QT_EGL_WAYLAND`, and related macro adjustments (`EGL_NO_X11`, `USE_X11`, `WAYLAND`).
  - After including EGL headers, undefines common X11 macro names (`Status`, `None`, etc.) to avoid namespace collisions.
  - `qt_egl_cast` and `QtEglConverter` specializations for pointer/integer width-safe conversions.
- **Dependencies**
  - Qt Core private globals, EGL headers, stdint.
- **Integration role**
  - Foundational private header used by EGL platform code to keep includes and casts consistent across targets.
- **Risks**
  - Macro environment is delicate; ordering/inclusion changes can reintroduce symbol conflicts.
  - Narrowing conversion specialization (`uintptr_t` -> `uint32_t`) is explicitly lossy on wider pointers if misused.
- **Study notes**
  - Treat as low-level portability glue; most higher-level EGL behavior lives in `qeglconvenience`/`qeglplatformcontext`.

