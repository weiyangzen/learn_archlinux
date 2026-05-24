## `sources/gaming/wine/dlls/opengl32/unix_thunks.c` (CHUNK `chunk-782eb5de1ee2-00003-of-00013`)

**Purpose**
- This chunk is a dense dispatch layer of `ext_gl*` thunk functions that forward Wine-side OpenGL calls into Unix OpenGL driver entrypoints via a per-thread function table.
- Each thunk unwraps a typed `*_params` struct, checks function availability, executes the backend call, and returns `NTSTATUS` (`STATUS_SUCCESS` / `STATUS_NOT_IMPLEMENTED`).

**Important symbols / patterns**
- `params->teb->glTable` and `const struct opengl_funcs *funcs`: core dynamic dispatch mechanism.
- Repeated guard pattern: `if (!funcs->p_glXxx) return STATUS_NOT_IMPLEMENTED;`.
- Return-value marshalling pattern: functions with GL return values write into `params->ret`.
- State-tracking hook: many mutating calls invoke `set_context_attribute(params->teb, -1 /* unsupported */, NULL, 0)`.
- Special wrappers/helpers used in this chunk:
  - `wrap_glGetUnsignedBytevEXT`
  - `wrap_glImportSyncEXT`
  - `wrap_glNamedFramebufferDrawBuffer`, `wrap_glNamedFramebufferDrawBuffers`, `wrap_glNamedFramebufferReadBuffer`
  - `get_default_fbo(...)` for DSA-style framebuffer calls when `framebuffer == 0`
  - `get_unix_sync(...)` in `ext_glIsSync`

**Dependencies**
- Depends on the `opengl_funcs` table layout matching every `p_gl*` symbol used.
- Depends on marshalling structs (`struct glX_params`) being ABI-correct for argument order/types/pointer sizes.
- Uses OpenGL constants/types (e.g., `GL_DRAW_FRAMEBUFFER`) and Wine NT status conventions.
- Relies on helper translation layers for sync objects, default FBO mapping, and special entrypoint behavior.

**Integration role**
- Sits between Wine’s Windows-facing `opengl32` API surface and Unix GL implementation, enabling runtime capability checks and extension fan-out (ARB/EXT/NV/OES/APPLE/ATI/etc. variants).
- Encodes compatibility behavior: unsupported extension entrypoints fail gracefully with `STATUS_NOT_IMPLEMENTED` rather than hard crash.

**Risks**
- High maintenance risk from extreme repetition: easy to introduce argument-order or struct-field mismatches.
- Runtime behavior variance: many extension paths can silently be unavailable depending on driver-provided function table population.
- State coherence risk: broad use of `set_context_attribute(...unsupported...)` may be coarse-grained for fine state invalidation/debugging.
- Interop edge risk in wrappers (`ImportSync`, default FBO substitution, sync handle conversion) where semantic mismatches can surface only under specific drivers/apps.
- This chunk ends mid-function (`ext_glPassTexCoordATI`), so local reasoning is partial.

**Study notes**
- Read this file as generated/mechanical thunk glue organized alphabetically by GL symbol family.
- For debugging, trace in this order: params struct definition -> thunk body -> `opengl_funcs` population site -> helper wrapper implementation.
- Prioritize spot checks on wrappers that transform handles/object IDs (`Sync`, `Framebuffer`, memory/semaphore import) and any function with nontrivial argument rewriting.
