# Research: sources/desktop/qtbase/src/gui/opengl/platform/unix/qglxconvenience.cpp

Source group: `group-014364-f9171d0ef588`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/gui/opengl/platform/unix/qglxconvenience.cpp`

**Purpose**
- Implements GLX-side format negotiation helpers for Qt’s Unix OpenGL path.
- Converts between `QSurfaceFormat` requests and GLX/X11 config objects (`GLXFBConfig`, `XVisualInfo`).
- Provides graceful fallback logic when an exact framebuffer format is unavailable.

**Important Symbols / Configuration**
- `qglx_buildSpec(...)`: builds GLX attribute list from `QSurfaceFormat` (color/depth/stencil/MSAA/stereo/double-buffer/sRGB).
- `qglx_findConfig(...)`: primary FBConfig selection; prefers exact match, then compatible match, then progressively reduced format.
- `qglx_findVisualInfo(...)`: FBConfig-based visual lookup with fallback to legacy `glXChooseVisual`.
- `qglx_surfaceFormatFromGLXFBConfig(...)` and `qglx_surfaceFormatFromVisualInfo(...)`: reverse-map actual GLX/X11 capabilities into `QSurfaceFormat`.
- `qglx_reduceFormat(...)`: deterministic degradation ladder (10-bit -> 8-bit -> 1-bit channels, buffering, samples, depth, alpha, stencil, stereo, sRGB).
- `QGlxFlags::QGLX_SUPPORTS_SRGB` handling gates use of `GLX_FRAMEBUFFER_SRGB_CAPABLE_ARB`.
- `QXcbSoftwareOpenGLEnforcer`: temporary env override (`QT_XCB_FORCE_SOFTWARE_OPENGL` -> `LIBGL_ALWAYS_SOFTWARE=1`) scoped to selection calls.

**Dependencies**
- Qt Core/Gui: `QSurfaceFormat`, `QColorSpace`, logging, scoped pointers.
- X11/GLX: `Display`, `XVisualInfo`, `glXChooseFBConfig`, `glXGetFBConfigAttrib`, `glXChooseVisual`, `glXGetConfig`.
- Relies on Xlib memory ownership (`XFree`) wrapped via custom scoped deleters.

**Integration Role**
- Shared utility layer for Qt’s GLX platform plugin/context creation pipeline.
- Centralizes matching policy, fallback behavior, and sRGB capability probing so higher-level context code can request “best possible” format without duplicating GLX logic.

**Risks / Edge Cases**
- Global env mutation (`LIBGL_ALWAYS_SOFTWARE`) is process-wide; scoped, but still sensitive in multithreaded or concurrent GL init scenarios.
- Format reduction order may yield surprising visual downgrades (e.g., depth/stencil/sRGB loss) if callers assume strict guarantees.
- `actualAlpha` correction via `visual->depth - rgb` is heuristic; driver quirks may still produce mismatch.
- Legacy fallback (`glXChooseVisual`) can return less feature-complete visuals than FBConfig path.

**Study Notes**
- Track how callers interpret the mutated `QSurfaceFormat` returned after fallback; this is key to understanding downstream rendering assumptions.
- Compare sRGB path behavior when `QGLX_SUPPORTS_SRGB` flag is unset vs set.
- Verify where `highestPixelFormat` is used; current behavior short-circuits when alpha not requested.

---

### `sources/desktop/qtbase/src/gui/opengl/platform/unix/qglxconvenience_p.h`

**Purpose**
- Private (non-API) declaration header for GLX convenience helpers used inside Qt GUI internals.

**Important Symbols / Configuration**
- `enum QGlxFlags { QGLX_SUPPORTS_SRGB = 0x01 }`.
- Exported helpers:
  - `qglx_buildSpec`
  - `qglx_findVisualInfo`
  - `qglx_findConfig`
  - `qglx_surfaceFormatFromGLXFBConfig`
  - `qglx_surfaceFormatFromVisualInfo`
  - `qglx_reduceFormat`
- Defaults encode common window-surface selection via `GLX_WINDOW_BIT`.

**Dependencies**
- Qt: `QList`, `QSurfaceFormat`, private global header (`qglobal_p.h`).
- Platform: X11 `Xlib.h`, GLX `glx.h`.

**Integration Role**
- Defines the internal contract between GLX platform/context code and the concrete matching implementation in `qglxconvenience.cpp`.
- Acts as a reusable boundary for multiple Unix OpenGL components in QtBase.

**Risks / Notes**
- Marked explicitly as unstable private header; signatures/behavior can change across Qt versions.
- Consumers must treat outputs as mutable negotiation results, not strict mirrors of input requests.

**Study Notes**
- Useful entry point for mapping all GLX format-selection call sites in QtBase: search for `qglx_findConfig`/`qglx_findVisualInfo` to follow lifecycle from request to actual context setup.

