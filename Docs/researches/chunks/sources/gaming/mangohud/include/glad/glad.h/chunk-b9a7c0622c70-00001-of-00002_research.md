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
