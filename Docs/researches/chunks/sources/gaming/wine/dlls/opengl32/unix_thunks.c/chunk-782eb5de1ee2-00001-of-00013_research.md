## CHUNK Notes: `sources/gaming/wine/dlls/opengl32/unix_thunks.c` (chunk-782eb5de1ee2-00001-of-00013)

### Purpose
This chunk is the front portion of an **auto-generated Wine OpenGL thunk layer** (`DO NOT EDIT`), mapping Windows-side OpenGL/WGL calls into Unix-side driver function pointers.  
Each thunk unpacks a `*_params` struct, checks function availability, invokes the target (directly or via `wrap_*` helpers), and returns `NTSTATUS`.

### Important Symbols / Configuration
- `WINE_DEFAULT_DEBUG_CHANNEL(opengl)`: routes logs to Wine’s `opengl` debug channel.
- `static GLboolean const_false; static GLboolean const_true = 1;`: reused for state-cache writes.
- Core dispatch pattern:
  - `const struct opengl_funcs *funcs = params->teb->glTable;`
  - `if (!funcs->p_...) return STATUS_NOT_IMPLEMENTED;`
  - call `funcs->p_...(...)` or wrapper
  - optional `set_context_attribute(...)`
- WGL/DC/context routing:
  - `get_context_funcs(...)`, `get_dc_funcs(...)`
  - `wrap_wgl*` helpers for context-sensitive calls.
- State/FBO helpers seen in this chunk:
  - `set_context_attribute(...)`
  - `resolve_default_fbo(...)`
  - `get_default_fbo(...)`
  - `set_current_fbo(...)`
- Build hint:
  - `#pragma makedep unix` inside `#if 0` indicates generated dependency metadata for Unix build path.

### Dependencies
- Wine/Windows headers: `ntstatus.h`, `windef.h`, `winbase.h`, `wingdi.h`.
- Internal OpenGL bridge headers: `unixlib.h`, `unix_private.h`.
- Relies heavily on externally defined:
  - `struct opengl_funcs` with many `p_gl*`/`p_wgl*` function pointers
  - `*_params` structs for every entrypoint
  - wrapper/state helper functions listed above.

### Integration Role
- Sits between Wine user-mode OpenGL entrypoints and Unix GL implementation.
- Provides per-entrypoint capability gating (`STATUS_NOT_IMPLEMENTED`) instead of crashing on missing extensions.
- Normalizes special behavior for selected APIs via wrappers (e.g., clear/read/draw/viewport/error/string/FBO-related paths).
- Updates Wine-side context attribute cache for some stateful APIs (e.g., `glEnable`, `glDisable`, `glDepthFunc`, `glShadeModel`, `glViewport`).

### Risks / Observations
- **Generated-volume risk:** enormous repetitive surface area; behavior bugs can be systemic if generator logic is wrong.
- **State cache coverage is uneven:** many calls use `set_context_attribute(..., -1 /* unsupported */...)`, so cache tracking is partial and easy to misinterpret.
- **Default FBO remapping complexity:** APIs like `glBindFramebuffer*` and named-FBO calls remap `0` via `get_default_fbo`; subtle correctness issues can appear if target-specific mapping is wrong.
- **Extension availability path:** missing function pointers return `STATUS_NOT_IMPLEMENTED`; callers must correctly handle this status.
- **Chunk is partial:** this slice ends mid-function (`ext_glCopyConvolutionFilter2DEXT`), so full-table wiring and dispatcher registration are not visible here.

### Study Notes
- Read this file as a **template-generated pattern**, not hand-authored logic.
- Track three families for faster understanding:
  - `wgl_*`: context/DC management
  - `gl_*`: core OpenGL 1.x style entrypoints
  - `ext_*`: extension-heavy surface
- For behavior debugging, prioritize wrapper-backed calls (`wrap_gl*`, `wrap_wgl*`) and FBO helpers over plain pass-through thunks.
