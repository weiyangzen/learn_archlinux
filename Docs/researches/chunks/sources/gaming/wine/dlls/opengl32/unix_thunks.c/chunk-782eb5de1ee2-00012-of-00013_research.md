### `sources/gaming/wine/dlls/opengl32/unix_thunks.c` (chunk `chunk-782eb5de1ee2-00012-of-00013`)

**Purpose**
- This slice is a large WOW64 thunk layer for OpenGL/WGL extension calls: it marshals 32-bit caller arguments (`PTR32`) into 64-bit Unix-side calls and forwards them through `teb->glTable` function pointers.
- It covers many `glVertex*`, `glVertexAttrib*`, `glWindowPos*`, sync/semaphore/video-capture calls, and WGL pbuffer/context/pixelformat helpers.
- It also shows the beginning of the `__wine_unix_call_wow64_funcs[]` dispatch table, which maps call IDs to thunk functions.

**Important symbols / configuration patterns**
- Core bridge pattern:
  - `TEB *teb = get_teb64(params->teb);`
  - `const struct opengl_funcs *funcs = teb->glTable;`
  - `if (!funcs->p_...) return STATUS_NOT_IMPLEMENTED;`
  - invoke `funcs->p_...(...)`
  - often `set_context_attribute(teb, -1 /* unsupported */, NULL, 0);`
  - `return STATUS_SUCCESS;`
- Pointer conversion helpers:
  - `ULongToPtr(params->ptr32_field)` for pointer args.
  - `(GLintptr)ULongToPtr(params->offset)` for pointer-sized offsets.
  - `copy_wow64_ptr32s()` + `free()` for 32-bit arrays that need width adaptation.
  - `get_unix_sync()` for sync handle translation.
  - `return_wow64_string()` for returning string pointers safely.
- WGL resource routing helpers:
  - `get_dc_funcs()`, `get_pbuffer_funcs()` choose function table by `HDC`/pbuffer handle.
  - wrapper helpers (`wrap_wglCreateContextAttribsARB`, `wrap_wglCreatePbufferARB`, `wrap_wglMakeContextCurrentARB`) handle special object/context lifecycle.

**Dependencies**
- Wine WOW64 ABI/thunk machinery (`NTSTATUS`, `STATUS_*`, `TEB`, handle/pointer conversion helpers).
- `struct opengl_funcs` vtable with many extension entry points.
- GL/WGL extension ecosystems across vendors (`ARB`, `EXT`, `NV`, `ATI`, `APPLE`, `MESA`, `WINE`).

**Integration role**
- This is a compatibility-critical boundary between 32-bit Windows OpenGL callers and 64-bit Unix driver calls in Wine.
- The dispatch array is effectively an ABI contract: index/order must match the caller-side syscall ID mapping.

**Risks / edge cases**
- Several explicit stubs remain unimplemented in this slice (`glVertexPointerListIBM`, `glVertexPointervINTEL`, `wglAllocateMemoryNV`) and always return `STATUS_NOT_IMPLEMENTED`.
- Minimal validation of incoming pointer/count combinations; most calls trust guest-provided pointers after widening.
- `copy_wow64_ptr32s()` result handling is thin (no explicit failure branch in shown code).
- Heavy manual repetition across hundreds of wrappers increases prototype/order mismatch risk in both thunk function and dispatch table.
- `set_context_attribute(... -1 /* unsupported */)` suggests limited/placeholder state tracking for many extension calls.

**Study notes**
- Treat this region as mostly template-generated glue; focus review on non-template exceptions:
  - wrappers that write back outputs (`params->ret`, string return helpers),
  - wrappers with resource lookup (`get_dc_funcs/get_pbuffer_funcs`),
  - wrappers with conversions/allocations (`copy_wow64_ptr32s`, sync translation).
- For deeper auditing, verify:
  - dispatch table index alignment with the caller side,
  - pointer-width safety for offset/array arguments,
  - behavior parity for the few stubbed extensions.
