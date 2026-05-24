## `sources/gaming/wine/dlls/opengl32/unix_thunks.c` (chunk `00009/00013`)

### Purpose
This chunk is a large WOW64 thunk layer for OpenGL extension/core entry points. Each `wow64_ext_gl*` function unmarshals 32-bit guest arguments, resolves the 64-bit thread GL dispatch table (`teb->glTable`), conditionally calls the native GL proc, and returns `NTSTATUS`.

### Important symbols and patterns
- `get_teb64(params->teb)`: resolves 64-bit `TEB` from 32-bit caller context.
- `const struct opengl_funcs *funcs = teb->glTable`: per-thread OpenGL function table.
- Guard pattern: `if (!funcs->p_glXxx) return STATUS_NOT_IMPLEMENTED;`
- Pointer translation: `ULongToPtr`, `PtrToUlong`, `UlongToHandle`; pervasive for `PTR32` fields.
- Return-value marshalling via struct fields like `params->ret`.
- State-touch hinting after mutating calls: `set_context_attribute(teb, -1 /* unsupported */, NULL, 0)`.
- Helper wrappers used for nontrivial bridging:
  - `copy_wow64_ptr32s(...)` + `free(...)` for pointer-array arguments (`glMultiDraw*`, `glGetUniformIndices`, etc.).
  - `wow64_glMapBuffer`, `wow64_glMapBufferRange`, `wow64_glMapNamedBuffer*` for mapped-pointer handling.
  - `wrap_glImportSyncEXT`, `wrap_glGetUnsignedBytevEXT`.
  - `get_default_fbo(...)` when named framebuffer APIs receive `framebuffer == 0`.
  - `get_unix_sync(...)` for `glIsSync`.

### Dependencies
- Wine WOW64/NT glue (`NTSTATUS`, `TEB`, pointer conversion helpers).
- OpenGL dispatcher struct `opengl_funcs` with many extension slots.
- C runtime `free`.
- Internal GL-context bookkeeping (`set_context_attribute`, default FBO handling, sync wrappers).

### Integration role
This section is the compatibility bridge between 32-bit Windows OpenGL callers and Unix-host 64-bit GL implementations. It is largely mechanical but critical: it preserves ABI correctness and ensures extension coverage without exposing host pointer/layout details.

### Risks and gaps
- Multiple explicit stubs (`FIXME ... stub!` then `STATUS_NOT_IMPLEMENTED`), e.g. `glGetUniformOffsetEXT`, `glGetVariantPointervEXT`, `glGetVertexArrayPointer*`, `glMapObjectBufferATI`, `glMapTexture2DINTEL`, etc.
- Pointer-width and signedness conversions (`PTR32` ↔ `GLintptr`/`GLsizeiptr`) are high-risk for subtle truncation/aliasing bugs.
- Heavy copy-paste surface: easy to introduce wrong field mapping (e.g., typo-like names such as `srxY`) or miss `free`.
- Chunk is partial (starts/ends mid-function), so full control-flow registration/dispatch table population is not visible here.

### Study notes
- Treat this as generated-pattern code: verify by pattern diffing neighboring chunks, not by reading every function in isolation.
- Prioritize auditing:
  1. Stubbed functions and their call frequency.
  2. All functions returning pointers/handles (`Map*`, `Get*Pointer*`, sync import/export).
  3. Multi-draw APIs that convert arrays of pointers/counts.
