## `sources/gaming/wine/dlls/opengl32/unix_thunks.c` (chunk `782eb5de1ee2-00007-of-00013`)

### Purpose
This chunk is a large WOW64 thunk layer for OpenGL/WGL extension entrypoints: it marshals 32-bit guest arguments (`PTR32`) into host pointers/types, dispatches to Unix-side GL function pointers, and returns `NTSTATUS` to Wine’s syscall boundary.

### Important symbols and patterns
- `wow64_ext_gl*` functions: one thunk per GL API/extension symbol.
- `get_teb64(params->teb)` and `teb->glTable`:
  - Per-thread access to `struct opengl_funcs` dispatch table.
- Capability gate:
  - `if (!funcs->p_glXxx) return STATUS_NOT_IMPLEMENTED;`
- Pointer/size marshalling:
  - `ULongToPtr(...)` for pointer args.
  - Casts to `GLintptr` / `GLsizeiptr` for offset/size-style params.
  - `copy_wow64_ptr32s(...)` + `free(...)` for pointer arrays.
- Context/state bookkeeping:
  - Very frequent `set_context_attribute(teb, -1 /* unsupported */, NULL, 0)`.
  - FBO helpers for zero/default IDs: `get_default_fbo`, `set_current_fbo`, `resolve_default_fbo`.
- Internal resource synchronization/wrappers:
  - `pthread_mutex_lock(&wgl_lock)` around buffer invalidation paths.
  - `invalidate_buffer_target(...)`, `free_buffer(...)`.
  - Wrapper helpers: `wow64_glBufferStorage`, `wow64_glDeleteBuffers`, `wrap_glDrawBuffers`, `wrap_glDebugMessageCallback`, `wrap_glCreateSyncFromCLeventARB`, `get_unix_sync`.

### Dependencies
- Wine WOW64 and NT layers (`NTSTATUS`, `TEB`, pointer conversion helpers).
- OpenGL ABI/types and a large extension function-pointer table (`struct opengl_funcs`).
- Internal Wine OpenGL state/cache helpers (FBO tracking, buffer tracking, sync wrapping).
- POSIX threading for lock-based coordination (`wgl_lock`).

### Integration role
This code is the mechanical bridge between 32-bit Windows OpenGL callers and 64-bit Unix GL drivers in Wine. It preserves API surface breadth (core + many vendor extensions) while injecting Wine-specific state tracking where needed (FBO remapping, buffer cache invalidation, callback/sync wrapping).

### Risks / caveats in this chunk
- Very high repetition: easy to introduce copy/paste mismatches in symbol-to-function routing.
- Several array-copy call sites do not visibly check allocation failure before dispatch.
- Mixed state-tracking behavior: many thunks call `set_context_attribute`, but some return-value-only helpers omit it; correctness depends on external assumptions.
- Pointer-width/offset conversions rely on correct `PTR32` semantics; subtle overflow/truncation bugs are possible at boundaries.
- Explicit stubs remain (`glColorPointerListIBM`, `glColorPointervINTEL`): known feature gaps.

### Study notes
- Treat this file as generated-pattern code with selective handwritten exceptions.
- For debugging behavior, focus on exceptional paths first:
  - default FBO translation,
  - buffer invalidation+lock sections,
  - callback/sync wrappers,
  - `copy_wow64_ptr32s` users.
- Next chunk likely continues the same thunk stream; track whether dispatch table registration or syscall mapping appears later.
