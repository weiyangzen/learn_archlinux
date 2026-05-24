# Research: sources/graphics/mesa/include/GL/mesa_glinterop.h

Source group: `group-020641-5cf3c39324c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/include/GL/gl.h`
- **Purpose:** Core Mesa/OpenGL C API header for legacy OpenGL (1.1/1.2/1.3 + `GL_ARB_imaging`), including base types, enums, and function prototypes.
- **Important symbols/configuration:** `GLAPI`, `GLAPIENTRY`, `APIENTRYP` calling/visibility macros; core typedefs (`GLenum`, `GLuint`, etc.); version flags (`GL_VERSION_1_1`, `GL_VERSION_1_2`, `GL_VERSION_1_3`); large token sets for fixed-function pipeline; many `PFN*PROC` function-pointer typedefs; optional legacy-extension behavior via `GL_GLEXT_LEGACY`.
- **Dependencies:** Platform/compiler conditionals (`_WIN32`, `__CYGWIN__`, GCC visibility); conditional `#include <windows.h>`; includes `<GL/glext.h>` unless `GL_GLEXT_LEGACY`.
- **Integration role:** Canonical ABI surface between applications/loaders and Mesa `libGL`; provides both direct prototypes and function-pointer types used by extension loaders.
- **Risks:** Header-order/calling-convention mismatches on Windows; compile-time presence of enums/prototypes does not imply runtime support; legacy + extension duplicate naming can cause confusion; extension prototype exposure depends on macro gates.
- **Study notes:** Treat this as a compatibility-heavy “umbrella” header mixing core legacy API and selected extension shims (`GL_ARB_multitexture`, `GL_OES_EGL_image`, old Mesa/ATI blocks).

### `sources/graphics/mesa/include/GL/glx.h`
- **Purpose:** Legacy GLX core interface header for X11 platforms (GLX 1.1–1.4).
- **Important symbols/configuration:** GLX visual/FBConfig/pbuffer tokens, error codes, drawable/context typedefs (`GLXContext`, `GLXFBConfig`, `GLXDrawable`), core `glX*` entrypoints, and function-pointer typedefs for 1.3/1.4 APIs; `GLX_ARB_get_proc_address` and `glXGetProcAddress`.
- **Dependencies:** Includes `<X11/Xlib.h>`, `<X11/Xutil.h>`, `<GL/gl.h>`; includes `<GL/glxext.h>` unless `GLX_GLXEXT_LEGACY`.
- **Integration role:** Base contract for creating/binding GL contexts on X11 and bridging to extension loading.
- **Risks:** Coexistence with generated `glxext.h` can duplicate concepts/tokens; runtime extension checks still required; portability limited to X11/GLX stacks.
- **Study notes:** This is the “classic” hand-maintained layer; extension expansion is delegated to `glxext.h`.

### `sources/graphics/mesa/include/GL/glxext.h`
- **Purpose:** Khronos-generated GLX extension registry header (version macro `GLX_GLXEXT_VERSION 20250203`).
- **Important symbols/configuration:** Massive catalog of `GLX_ARB/EXT/NV/MESA/SGI/SGIX/...` tokens, typedefs, and `PFN*PROC` signatures; optional prototypes guarded by `GLX_GLXEXT_PROTOTYPES`; compatibility type block for 64-bit sync-control values (`GLEXT_64_TYPES_DEFINED`).
- **Dependencies:** Requires GLX/X11/GL base types to already exist (typically via `glx.h`); conditionally includes integer type headers in OML section.
- **Integration role:** Primary source for extension ABI definitions used with `glXGetProcAddress*`.
- **Risks:** Very wide API surface with many vendor/legacy extensions not universally supported; compile-time declarations can outpace driver support; token overlap with older headers may create maintenance friction.
- **Study notes:** Best read as generated spec material, not implementation logic; focus on the subset of extensions actually queried at runtime.

### `sources/graphics/mesa/include/GL/mesa_glinterop.h`
- **Purpose:** Mesa-specific GL interop ABI for exporting GL objects to external consumers (notably OpenCL), with GLX/EGL/WGL entrypoint variants.
- **Important symbols/configuration:** Error/access enums (`MESA_GLINTEROP_*`), strict struct versioning (`*_VERSION` macros + `version` fields), core structs `mesa_glinterop_device_info`, `mesa_glinterop_export_in/out`, `mesa_glinterop_flush_out`, and API families `QueryDeviceInfo`, `ExportObject`, `FlushObjects`.
- **Dependencies:** `<stddef.h>`, `<stdint.h>`; forward declarations for GLX/EGL/WGL handles to avoid heavy header coupling; `GLsync` forward typedef.
- **Integration role:** Cross-driver/resource-sharing boundary (DMABUF on non-Windows, handle export on Windows), exposing mutable object view/range metadata and sync handoff.
- **Risks:** Caller must manage exported handle lifetime (`close()`/`CloseHandle()`); misuse of struct version negotiation can corrupt assumptions; driver-data buffers are staging-only (no retained pointer ownership); target/object/miplevel validity is strict.
- **Study notes:** Interface explicitly guarantees backward-compatible struct growth only; consumers must read only fields supported by negotiated `version`.

### `sources/graphics/mesa/include/GL/wglext.h`
- **Purpose:** Khronos-generated WGL extension header for Windows (`WGL_WGLEXT_VERSION 20250203`).
- **Important symbols/configuration:** Large set of `WGL_ARB/EXT/NV/AMD/I3D/OML/...` tokens and `PFNWGL*PROC` typedefs; optional prototypes under `WGL_WGLEXT_PROTOTYPES`; conditional Windows include/`WINAPI` usage.
- **Dependencies:** Windows types (`HDC`, `HGLRC`, `HANDLE`, etc.) via `<windows.h>` when needed; relies on GL scalar types (`GLenum`, `GLuint`, etc.) being available from OpenGL headers.
- **Integration role:** Declares Windows-specific extension entrypoints for context creation, pixel format selection, pbuffers, swap control, DX interop, GPU affinity, and more.
- **Risks:** Include-order issues if GL base types are missing; runtime support must be queried despite declarations; vendor-heavy extension space increases portability/maintenance complexity.
- **Study notes:** Treat as declaration-only registry output; real capability comes from `wglGetProcAddress` + extension-string checks.

