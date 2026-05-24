## `sources/gaming/wine/dlls/opengl32/unix_thunks.c` (chunk `chunk-782eb5de1ee2-00013-of-00013`)

### Purpose
- This tail chunk contains two major pieces:
1. The end of a very large WOW64 thunk-function array (`__wine_unix_call_wow64_funcs`) covering many `wow64_ext_gl*` / `wow64_ext_wgl*` entrypoints.
2. A comprehensive **null OpenGL/WGL backend**: `null_*` function implementations plus a `null_opengl_funcs` vtable wiring those stubs into `struct opengl_funcs`.

### Important symbols / configuration
- `__wine_unix_call_wow64_funcs` + `C_ASSERT(ARRAYSIZE(__wine_unix_call_wow64_funcs) == funcs_count);`
  - Compile-time guard that thunk table size matches expected dispatch count.
- `null_wgl*` and `null_gl*` functions
  - Uniform behavior: `WARN("unsupported\n")`; most return failure/zero/no-op.
  - Notable explicit error path: `null_wglGetPixelFormat()` calls `RtlSetLastWin32Error(ERROR_INVALID_PIXEL_FORMAT)`.
  - `null_glGetError()` returns `GL_INVALID_OPERATION`.
- `struct opengl_funcs null_opengl_funcs`
  - Central fallback vtable assigning nearly all legacy fixed-function GL pointers and selected WGL pointers to null handlers.

### Dependencies
- OpenGL/WGL scalar and handle types (`GL*`, `HDC`, `HGLRC`, etc.).
- Wine diagnostics and Win32 error plumbing: `WARN`, `RtlSetLastWin32Error`, `ERROR_INVALID_PIXEL_FORMAT`.
- Compile-time utilities/macros: `C_ASSERT`, `ARRAYSIZE`, and `funcs_count`.
- External definition of `struct opengl_funcs` and dispatch consumers elsewhere in `opengl32`.

### Integration role
- Acts as a **safe fallback dispatch layer** when a real GL implementation/path is unavailable or intentionally disabled.
- The WOW64 thunk list suggests this file is also a binding surface between 32-bit guest calls and 64-bit Unix-side implementations; the assert protects ABI/table drift.

### Risks
- Many APIs degrade to no-op/failure; applications may misbehave in subtle ways if fallback is engaged unexpectedly.
- Some getters return null/zero (`null_glGetString`, etc.); callers that assume non-null may crash or mis-detect capabilities.
- High-volume `WARN("unsupported")` logging can create noisy diagnostics/perf overhead if hot paths hit stubs.
- Only the thunk array length is compile-time checked here; semantic mismatches in ordering or signature compatibility are not validated in this chunk.

### Study notes
- Next high-value trace points:
1. Where `null_opengl_funcs` is selected/installed.
2. Where non-null backend tables are built and swapped in.
3. How dispatch lookup maps to `__wine_unix_call_wow64_funcs` indices and `funcs_count`.
- Compare behavior of real `glGetError/glGetString` paths versus these stubs to understand app-visible failure modes.
