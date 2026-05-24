### `sources/gaming/wine/dlls/opengl32/unix_thunks.c` (chunk `chunk-782eb5de1ee2-00010-of-00013`)

**Purpose**
- This chunk is a large WOW64 thunk layer: each `wow64_ext_gl*` function unpacks 32-bit arguments, resolves a 64-bit TEB (`get_teb64`), dispatches into `teb->glTable` (`struct opengl_funcs`), and returns NTSTATUS codes.
- It bridges many OpenGL core/extension entry points (ARB/EXT/NV/ATI/OES/SGIX/SUN/AMD/APPLE/MESA) from 32-bit caller ABI to host-side OpenGL calls.

**Important symbols / behavior**
- Common dispatch pattern:
  - `if (!funcs->p_glX) return STATUS_NOT_IMPLEMENTED;`
  - call `funcs->p_glX(...)` with `ULongToPtr` for pointer args
  - `set_context_attribute( teb, -1 /* unsupported */, NULL, 0 );`
  - `return STATUS_SUCCESS;`
- Return-value thunks write back to argument struct (`params->ret = ...`) for APIs returning scalars/enums/bools.
- Buffer-sensitive calls (`glNamedBuffer*`) additionally use:
  - `pthread_mutex_lock(&wgl_lock)`
  - `invalidate_buffer_name(...)`
  - optional `free_buffer(...)`
  - helper `wow64_glNamedBufferStorage(...)`
- Some framebuffer-related calls normalize default FBO behavior:
  - `if (!framebuffer) framebuffer = get_default_fbo(teb, GL_DRAW_FRAMEBUFFER);`
  - or wrappers like `wrap_glNamedFramebufferDrawBuffer(s)` / `wrap_glNamedFramebufferReadBuffer`.
- Explicit stubs exist in this chunk (`FIXME ... stub!` + `STATUS_NOT_IMPLEMENTED`), e.g.:
  - `wow64_ext_glNormalPointerListIBM`
  - `wow64_ext_glNormalPointervINTEL`
  - `wow64_ext_glReplacementCodePointerSUN`

**Dependencies**
- WOW64/NT layer: `NTSTATUS`, `STATUS_SUCCESS`, `STATUS_NOT_IMPLEMENTED`, `TEB`, `get_teb64`.
- OpenGL dispatch table: `struct opengl_funcs` function pointers.
- Pointer conversion helpers/types: `PTR32`, `ULongToPtr`, `GLsizeiptr`, `GLintptr`.
- State/cache helpers: `set_context_attribute`, `get_default_fbo`, `invalidate_buffer_name`, `free_buffer`, `wow64_glNamedBufferStorage`, wrapper helpers for framebuffer ops.
- Concurrency primitive: `pthread_mutex` via `wgl_lock`.

**Integration role**
- This is plumbing code between Wine’s 32-bit Windows-facing GL entrypoints and Unix-side GL implementation.
- It likely feeds a generated or semi-generated export/thunk table, ensuring extension-heavy compatibility without writing per-call manual marshalling elsewhere.

**Risks**
- Stubbed functions can break apps relying on niche extensions (IBM/INTEL/SUN paths shown here).
- Large repetitive surface area risks signature drift (wrong type/order on any single thunk is hard to spot).
- 32-bit pointer/size marshalling (`PTR32` + casts to `GLsizeiptr/GLintptr`) is inherently bounded; incorrect assumptions can cause truncation/overflow issues.
- Locking is selective (mostly buffer invalidation paths), so correctness depends on external thread-safety guarantees.
- Frequent `set_context_attribute(... unsupported ...)` suggests limited context metadata tracking; subtle state-sync bugs may hide behind this.

**Study notes**
- Read this chunk as functional bands rather than linearly:
  - multicast/multi-GPU NV
  - named buffer/framebuffer/renderbuffer APIs
  - program parameters/uniforms/matrix uniforms (very large family)
  - path rendering NV
  - fixed-point OES and legacy compatibility calls
  - SUN replacement-code vertex families
  - sampler/scissor/sample-mask/state controls
- Many APIs appear in variant triplets (`core`, `ARB`, `EXT`, `NV`) with nearly identical marshalling; good targets for generator validation tests.
