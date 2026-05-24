## `sources/desktop/qtbase/src/gui/opengl/qopenglext.h` (chunk `00001/00004`)

### Purpose
Generated Khronos OpenGL extension header vendored in Qt (`GL_GLEXT_VERSION 20190228`), exposing:
- enum/token constants (`GL_*`)
- function-pointer typedefs (`PFNGL...PROC`)
- optional direct prototypes (`gl...`) when `GL_GLEXT_PROTOTYPES` is defined

This chunk covers core OpenGL blocks from `GL_VERSION_1_2` through `GL_VERSION_4_6`, then many `GL_ARB_*` extension blocks (partial; chunk ends mid-`GL_ARB_internalformat_query2`).

### Important symbols/configuration
- Guard and linkage: `__glext_h_`, `extern "C"` for C++.
- Platform calling convention setup:
  - Windows path includes `qt_windows.h` and defines `APIENTRY/APIENTRYP/GLAPI` fallback macros.
- Version gating pattern:
  - `#ifndef GL_VERSION_X_Y` blocks each define tokens + PFN typedefs + optional prototypes.
- Prototype toggle:
  - `#ifdef GL_GLEXT_PROTOTYPES` controls declaration of callable `gl*` APIs vs pointer-typedef-only usage.
- Cross-header int64 guard:
  - `GLEXT_64_TYPES_DEFINED` avoids duplicate 64-bit type declarations (notably shared with `glxext.h`).

### Dependencies
- Relies on OpenGL base scalar types (`GLenum`, `GLint`, `GLsizei`, etc.) being available from prior GL headers/context.
- Uses platform headers/types:
  - Windows (`qt_windows.h`)
  - integer headers (`inttypes.h` / `stdint.h`) for 64-bit API typedefs
  - OpenCL forward declarations in `GL_ARB_cl_event` (`struct _cl_context`, `struct _cl_event`)

### Integration role in Qt
- Serves as the canonical GL token/function signature catalog for Qt GUI/OpenGL layers.
- Enables Qt-side GL loader/wrapper code (e.g., QOpenGL function resolution layers) to:
  - resolve entry points by `PFNGL...PROC`
  - compile against consistent enum definitions across platforms/driver stacks.

### Risks / gotchas
- Registry snapshot is old (`2019-02-28`): newer GL/extension symbols may be absent.
- Macro/type collision risk with system `glext.h` if include order/macro guards are inconsistent.
- `GL_GLEXT_PROTOTYPES` can conflict with function-loader strategies on some platforms/toolchains.
- Many aliases/core-vs-ARB duplicates increase accidental mixed-API usage risk.
- Chunk is partial; last visible line truncates a define (`GL_VIEW_CLASS_ASTC_8x5_RGBA 0x...`), so completeness must be verified in later chunks.

### Study notes
- Treat this as declarations only (no behavior/logic).
- When auditing call sites:
  - verify required version/extension presence before use
  - map used `PFNGL...PROC` symbols to runtime loader paths
  - prefer core names where available; use `ARB` suffixed names only when needed for compatibility.
