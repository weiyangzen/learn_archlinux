# Research: sources/graphics/mesa/include/GLES2/gl2.h

Source group: `group-020644-46f9f8c35400`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/include/GLES2/gl2.h`

**Purpose**
- Canonical OpenGL ES 2.0 C API header for Mesa/Khronos consumers.
- Provides ES2 core type definitions, enum/token constants, function-pointer typedefs (`PFNGL...PROC`), and optional direct function prototypes (`gl...`).

**Important symbols / configuration**
- Include guards: `__gles2_gl2_h_`, feature guard `GL_ES_VERSION_2_0`.
- Calling convention indirection: `GL_APIENTRYP` defaults to `GL_APIENTRY*`.
- Prototype toggle: `GL_GLES_PROTOTYPES` defaults to `1`; when enabled, declares all `gl*` entry points.
- Generation metadata indicates:
  - API `gles2`, profile `common`
  - versions considered `2.x`
  - generated date `20250203`
  - no default/additional extensions emitted.
- Core typedefs from Khronos base types: `GLint`, `GLuint`, `GLfloat`, `GLsizeiptr`, `GLintptr`, `GLsync`, `GLint64`, `GLuint64`, etc.
- Large constant set for ES2 state/query/token space (buffers, shaders, textures, framebuffer, error codes, caps).

**Dependencies**
- `#include <GLES2/gl2platform.h>` for platform ABI macros (`GL_APICALL`, `GL_APIENTRY`).
- `#include <KHR/khrplatform.h>` for fixed-width and pointer-sized Khronos types.
- External linkage support via `extern "C"` for C++.

**Integration role**
- Acts as the ABI/API contract layer between application code and the GLES loader/driver implementation.
- Supports two integration styles:
  - Static prototype calls (`glBindBuffer(...)`) when prototypes are enabled.
  - Dynamic dispatch tables via `PFNGL...PROC` typedefs (EGL/loader-resolved function pointers).

**Risks / gotchas**
- Auto-generated file: manual edits are fragile and likely overwritten on regen/vendor update.
- Macro namespace pollution (`GL_*`, `GL_API*`) can conflict with mixed GL/GLES include order.
- `GL_GLES_PROTOTYPES=1` may conflict with projects expecting function-pointer-only loading.
- Header is ES2-core only; extension tokens/functions are intentionally absent here.

**Study notes**
- Read in layers: platform macros/types → constants → `PFNGL*` typedefs → conditional `gl*` prototypes.
- For portability debugging, verify compile units include matching `gl2platform.h`/`khrplatform.h` and consistent `GL_GLES_PROTOTYPES` settings.
- Treat this as interface definition; behavior/validation rules live in the GLES spec and driver implementation, not this header.

