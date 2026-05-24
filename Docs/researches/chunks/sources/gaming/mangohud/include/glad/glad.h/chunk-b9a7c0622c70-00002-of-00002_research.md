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
