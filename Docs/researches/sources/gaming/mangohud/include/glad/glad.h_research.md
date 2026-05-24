# Research: sources/gaming/mangohud/include/glad/glad.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/mangohud/include/glad/glad.h`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/mangohud/include/glad/glad.h/chunk-b9a7c0622c70-00001-of-00002_research.md` |
| 2 | 262144-287256 | `Docs/researches/chunks/sources/gaming/mangohud/include/glad/glad.h/chunk-b9a7c0622c70-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-b9a7c0622c70-00001-of-00002`

### `sources/gaming/mangohud/include/glad/glad.h` (chunk 1/2)

- **Purpose**
  - Auto-generated GL/GLES loader header (glad 0.1.33, 2020-04-09) that defines OpenGL/OpenGL ES types, enums, version flags, and function-pointer declarations.
  - Enables runtime symbol loading instead of link-time binding to a specific GL implementation.

- **Important symbols/configuration**
  - Generation config in header comment: `gl=4.6`, `gles2=3.2`, compatibility profile, extensions `GL_ARB_clip_control` + `GL_EXT_clip_control`, loader enabled.
  - Core loader API:
    - `GLAPI int gladLoadGL(void);`
    - `GLAPI int gladLoadGLLoader(GLADloadproc);`
    - `GLAPI int gladLoadGLES2Loader(GLADloadproc);`
    - `GLAPI struct gladGLversionStruct GLVersion;`
  - Platform/export plumbing:
    - `APIENTRY`, `APIENTRYP`, `GLAPI` macros for calling convention and DLL visibility.
  - Header conflict guards:
    - Errors if `__gl_h_`, `__gl2_h_`, `__gl3_h_` were already included.
  - Massive enum/type surface (`GLenum`, `GLuint64`, `GLsync`, etc.) plus per-version feature flags like `GLAD_GL_VERSION_1_0 ... GLAD_GL_VERSION_4_5`.
  - Function-pointer pattern:
    - `PFN...PROC` typedef + `glad_glXxx` variable + `#define glXxx glad_glXxx` remap.

- **Dependencies**
  - Direct include: `<KHR/khrplatform.h>` for Khronos integer/float typedefs.
  - Runtime dependency on a valid context + platform proc resolver (e.g., GLX/EGL/WGL loader passed into `gladLoad*Loader`).

- **Integration role**
  - Central compatibility shim between MangoHud source and system GL drivers.
  - Allows one codebase to call GL APIs uniformly while resolving symbols at runtime and checking version availability via `GLAD_GL_VERSION_*`.

- **Risks / pitfalls**
  - Calling GL functions before successful `gladLoad*` can dereference null function pointers.
  - Include-order conflicts with system GL headers are intentionally hard-failed.
  - Compatibility profile exposes legacy fixed-function APIs; accidental use can reduce portability to core-only contexts.
  - Large generated header adds compile-time weight and can be noisy in diagnostics.
  - This chunk ends mid-`GL_VERSION_4_5` declarations (`glClearNamedFramebu...`), so final symbols/guards are incomplete here.

- **Study notes**
  - Treat as generated artifact; usually regenerate rather than hand-edit.
  - Pair review with the corresponding `glad.c` (or implementation unit) to confirm loader initialization flow and symbol resolution order.
  - In callers, verify explicit init path and error handling around `gladLoad*` return values and `GLAD_GL_VERSION_*` gates.

### Chunk 2: `chunk-b9a7c0622c70-00002-of-00002`

## `sources/gaming/mangohud/include/glad/glad.h` (chunk `00002/00002`)

### Purpose
This chunk is the tail of a generated GLAD OpenGL header. It declares function-pointer typedefs/externs and macro aliases for modern OpenGL/ES entry points, plus version/extension availability flags and enums.

### Important symbols and configuration
- DSA-era object APIs (mostly OpenGL 4.5 style): `glCreateTextures`, `glTextureStorage*`, `glTextureSubImage*`, `glCreateVertexArrays`, `glVertexArray*`, `glCreateSamplers`, `glCreateProgramPipelines`, `glCreateQueries`.
- Framebuffer/renderbuffer DSA calls: `glClearNamedFramebuffer*`, `glBlitNamedFramebuffer`, `glCheckNamedFramebufferStatus`, `glCreateRenderbuffers`, `glNamedRenderbufferStorage*`.
- Query/buffer interop: `glGetQueryBufferObject*`.
- Robustness/safe-read APIs: `glGetn*`, `glReadnPixels`, `glGetGraphicsResetStatus`.
- Version guards and flags:
- `GL_VERSION_4_6` with `GLAD_GL_VERSION_4_6` and functions like `glSpecializeShader`, `glMultiDraw*IndirectCount`, `glPolygonOffsetClamp`.
- `GL_ES_VERSION_2_0/3_0/3_1/3_2` with `GLAD_GL_ES_VERSION_*`; ES 3.2 additions include `glBlendBarrier`, `glPrimitiveBoundingBox`.
- Clip-control extension enums/flags:
- Constants like `GL_CLIP_ORIGIN_EXT`, `GL_CLIP_DEPTH_MODE_EXT`, and extension flags `GLAD_GL_ARB_clip_control`, `GLAD_GL_EXT_clip_control` with `glClipControlEXT`.
- Pattern used throughout: `typedef PFN...PROC`, `GLAPI glad_gl...`, `#define glX glad_glX` aliasing calls to loaded pointers.

### Dependencies
- Depends on GLAD runtime loader initialization elsewhere; these are declarations only.
- Depends on GL typedefs/macros (`GLenum`, `GLuint`, `GLAPI`, `APIENTRYP`) defined in earlier parts of this header or included GL platform headers.
- Extension/version flags are runtime-populated by GLAD loader logic (not in this chunk).

### Integration role
- Provides MangoHud (and any linked rendering code) compile-time access to modern GL/ES APIs via GLAD indirection.
- Enables feature-gated paths by checking `GLAD_GL_VERSION_*` / `GLAD_GL_*` extension integers before calling advanced functions.
- Serves as a compatibility layer across drivers where symbol resolution must be dynamic.

### Risks
- Calling aliased functions before GLAD init or without version/extension checks can dereference null function pointers.
- Macro aliasing (`#define glFoo glad_glFoo`) can obscure whether calls are direct GL vs loaded pointers during debugging.
- Mixed desktop GL and GLES declarations in one header can cause misuse if runtime/context expectations are not enforced.
- This is generated code; manual edits are brittle and likely to be overwritten.

### Study notes
- Treat this chunk as API surface inventory, not behavior implementation.
- Group study by API families seen here: DSA resources, robust readback (`glGetn*`), indirect-count drawing, clip-control.
- Verify call sites in MangoHud check capability flags before using 4.5/4.6/EXT/ES-specific symbols.
