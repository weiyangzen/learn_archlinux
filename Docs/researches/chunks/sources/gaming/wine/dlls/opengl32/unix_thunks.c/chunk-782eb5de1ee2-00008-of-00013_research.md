## CHUNK Notes: `sources/gaming/wine/dlls/opengl32/unix_thunks.c` (bytes 1835008–2097152)

### Purpose
This chunk is a large WOW64 thunk layer segment: it marshals 32-bit Windows-side OpenGL extension calls into 64-bit Unix OpenGL function pointers (`teb->glTable`) and returns `NTSTATUS` results.

### Important symbols / patterns
- Core call path pattern:
  - `TEB *teb = get_teb64(params->teb);`
  - `const struct opengl_funcs *funcs = teb->glTable;`
  - `if (!funcs->p_glXxx) return STATUS_NOT_IMPLEMENTED;`
  - call `funcs->p_glXxx(...)` with pointer/size conversions
- ABI conversion helpers:
  - `PTR32` for 32-bit guest pointers
  - `ULongToPtr`, `UlongToHandle`, `PtrToUlong`
  - casts to `GLintptr`/`GLsizeiptr` for offset/size APIs
- Context/state helpers used selectively:
  - `set_context_attribute(...)` after many mutating calls
  - `push_default_fbo` / `pop_default_fbo`, `get_default_fbo` for FBO-0 translation
  - wrapper helpers: `wrap_glFenceSync`, `wow64_glFlushMappedBufferRange`, `wow64_glGetBufferPointerv`, `wrap_glGetFramebufferParameteriv`, `return_wow64_string`, `get_unix_sync`
- Visible unimplemented stubs (`FIXME ... stub!`):
  - e.g. `glEdgeFlagPointerListIBM`, `glFogCoordPointerListIBM`, `glGetPointerIndexedvEXT`, `glGetPointeri_vEXT`, `glGetTexParameterPointervAPPLE`

### Dependencies
- Wine internals: `TEB`, NTSTATUS codes, WOW64 conversion macros/helpers.
- OpenGL dispatch table: `struct opengl_funcs` with per-extension function pointers.
- Correct GL extension availability in backend driver/runtime.
- Internal default-FBO and sync-handle translation helpers.

### Integration role
This is infrastructure glue between:
- 32-bit Windows app ABI (guest pointers/types)
- Wine’s 64-bit Unix OpenGL backend dispatch
It ensures extension-heavy APIs (draw/FBO/generation/query/getters/debug/perf APIs) are callable under WOW64 without direct app awareness.

### Risks / fragility
- Pointer-width/offset conversion mistakes (`PTR32` -> pointer -> `GLintptr`) can corrupt memory or query results.
- Inconsistent side-effect bookkeeping (`set_context_attribute` present for many writes, usually absent on getters) can cause subtle state-tracking drift if misapplied.
- Stubbed functions return `STATUS_NOT_IMPLEMENTED`, which may break apps using older/vendor-specific extensions.
- FBO 0 remapping logic is correctness-critical; wrong translation affects framebuffer attachment/query behavior.
- Output marshaling writes directly to guest-provided pointers; invalid guest buffers can fault if not guarded elsewhere.

### Study notes
- Treat this as mostly generated/templated thunk code; review by pattern families, not function-by-function first.
- Separate auditing into:
  1. pure pass-through getters,
  2. mutators with context/FBO wrappers,
  3. special wrappers (sync, pointer-returning, string-returning).
- High-value verification targets: functions using custom wrappers and those with `framebuffer==0` translation, plus all `FIXME` stubs.
