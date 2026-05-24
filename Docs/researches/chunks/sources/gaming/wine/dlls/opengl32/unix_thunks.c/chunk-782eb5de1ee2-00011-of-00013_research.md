## CHUNK Notes: `sources/gaming/wine/dlls/opengl32/unix_thunks.c` (`chunk-782eb5de1ee2-00011-of-00013`)

**Purpose**
- This chunk is a large WOW64 thunk layer segment for OpenGL entrypoints (`wow64_ext_gl*`).
- It bridges 32-bit caller argument layouts to 64-bit Wine/OpenGL dispatch calls via `teb->glTable` function pointers.

**Important symbols / patterns**
- `get_teb64(params->teb)`: resolves 64-bit `TEB` from 32-bit handle.
- `const struct opengl_funcs *funcs = teb->glTable;`: per-thread GL dispatch table.
- Guard pattern: `if (!funcs->p_glXxx) return STATUS_NOT_IMPLEMENTED;`.
- Pointer widening: `ULongToPtr(params->ptr32_field)` for array/string/blob arguments.
- Post-call hook: `set_context_attribute(teb, -1 /* unsupported */, NULL, 0)` appears on nearly every path.
- Status contract: `STATUS_SUCCESS` on call completion, `STATUS_NOT_IMPLEMENTED` if function pointer missing.
- Special marshalling helpers:
  - `copy_wow64_ptr32s(...)` + `free(...)` for `char**` style inputs (`glShaderSource*`, `glTransformFeedbackVaryings*`).
  - `wow64_glUnmapBuffer` / `wow64_glUnmapNamedBuffer` wrappers for unmap semantics.
- Explicit stubs in this chunk:
  - `wow64_ext_glSecondaryColorPointerListIBM`
  - `wow64_ext_glTexCoordPointerListIBM`
  - `wow64_ext_glTexCoordPointervINTEL`
  - These log `FIXME` and return `STATUS_NOT_IMPLEMENTED`.

**Dependencies**
- Wine internals: `TEB`, WOW64 helpers, NTSTATUS values, debug macros (`FIXME`).
- OpenGL type system and ABI: `GL*` scalar/vector types, extension-specific typedefs (`GLhandleARB`, `GLvdpauSurfaceNV`, etc.).
- `opengl_funcs` table must be populated by upstream context/loader code.

**Integration role**
- Sits between 32-bit Windows app calls and Unix-side OpenGL driver calls in Wine.
- Preserves wide API coverage by mapping core + EXT/ARB/NV/OES/ATI/AMD/INTEL variants.
- Writes back out-params/returns into the caller’s argument block (`params->ret`, output arrays), enabling syscall-style thunk return behavior.

**Risks / maintenance concerns**
- Highly repetitive handwritten/generated wrappers: easy to introduce signature drift, wrong field type/order, or wrong pointer conversion.
- `PTR32` to pointer/intptr casts (`GLintptr`/`GLsizeiptr`) depend on correct ABI assumptions; mistakes can corrupt offsets/sizes.
- No visible validation on counts/lengths before pointer-array copying in this chunk; malformed inputs could stress memory/error paths.
- Stubbed functions create feature gaps for specific legacy/vendor paths.
- Uniform post-call `set_context_attribute(... unsupported ...)` suggests context tracking limitations that may hide capability/state nuances.

**Study notes**
- This segment heavily covers:
  - `glSecondaryColor*` families.
  - Shader/program uniform APIs (`glUniform*`, matrix uniforms, 64-bit uniform variants).
  - Texture/image/storage/subimage APIs including sparse/memory-backed variants.
  - Transform feedback, vertex array direct-state-access calls.
  - Vendor interop/sync APIs (VDPAU/NV semaphore/path/video hooks).
- Chunk begins and ends mid-stream (truncated at `wow64_ext_glVe...`), so surrounding registration/dispatch tables are outside this view.
