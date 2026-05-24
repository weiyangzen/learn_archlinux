## `sources/gaming/wine/dlls/opengl32/unix_thunks.c` (chunk `782eb5de1ee2-00002-of-00013`)

### Purpose
This chunk is a large thunk-dispatch block for OpenGL extension/core entrypoints. Each `ext_gl*` function bridges a Wine-side call into a Unix OpenGL driver function pointer table (`params->teb->glTable`) and returns `NTSTATUS`.

### Important symbols / patterns
- `struct <glFunc>_params *params = args;`
- `const struct opengl_funcs *funcs = params->teb->glTable;`
- Capability gate: `if (!funcs->p_glXxx) return STATUS_NOT_IMPLEMENTED;`
- Direct dispatch: `funcs->p_glXxx(...)`
- Success path: `return STATUS_SUCCESS;`
- Common post-call marker for stateful commands:  
  `set_context_attribute(params->teb, -1 /* unsupported */, NULL, 0);`
- Context/FBO helpers used in sensitive calls:
  - `resolve_default_fbo(...)`
  - `push_default_fbo(...)` / `pop_default_fbo(...)`
  - `get_default_fbo(...)` for named FBO APIs when framebuffer `0` is passed
- Wrapper helpers for special semantics:
  - `wrap_glDebugMessageCallback*`
  - `wrap_glDrawBuffers`
  - `wrap_glFramebuffer*`
  - `wrap_glFenceSync`, `wrap_glCreateSyncFromCLeventARB`
  - `wrap_glGetInteger64v`
  - `get_unix_sync(...)` for sync object translation

### Dependencies
- `opengl_funcs` function-pointer table population (else many calls return `STATUS_NOT_IMPLEMENTED`).
- Per-entrypoint `*_params` structs (likely generated/shared with thunk declarations).
- Wine context/thread state via `teb`.
- NT status constants (`STATUS_SUCCESS`, `STATUS_NOT_IMPLEMENTED`).
- GL object translation/default-FBO emulation helpers in surrounding file(s).

### Integration role
This code is the mechanical compatibility layer between Windows-facing OpenGL calls and Unix GL driver entrypoints. It also centralizes Wine-specific behavior for:
- default framebuffer virtualization,
- callback/sync handle wrapping,
- extension variant normalization (`ARB`/`EXT`/vendor suffix variants).

### Risks
- Boilerplate volume makes signature mismatches easy to introduce (wrong param order/type can compile but misbehave).
- Inconsistent state bookkeeping risk: many mutators call `set_context_attribute`, most `glGet*` paths do not (likely intentional, but easy to regress).
- Default FBO handling is subtle; missing `push/pop` or wrong `resolve_default_fbo` usage can break framebuffer semantics.
- Wrapper paths (`sync`, debug callback) are lifetime/thread-sensitive.
- Behavior under missing extensions depends on `STATUS_NOT_IMPLEMENTED`; app compatibility may vary.

### Study notes
- This chunk transitions from mostly mutating APIs (`Copy*`, `Create*`, `Delete*`, `Draw*`, `Framebuffer*`) to query-heavy `glGet*` APIs.
- Query wrappers usually skip `set_context_attribute`, which suggests a deliberate “no context state mutation” policy.
- The excerpt starts and ends mid-file (partial view), so surrounding registration/dispatch tables should be reviewed to confirm mapping completeness and codegen consistency.
