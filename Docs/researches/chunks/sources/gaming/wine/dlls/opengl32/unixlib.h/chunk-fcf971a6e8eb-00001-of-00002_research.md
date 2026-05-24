## `sources/gaming/wine/dlls/opengl32/unixlib.h` (chunk 1/2)

### Purpose
- Auto-generated ABI header for Wine `opengl32` Unix bridge (`/* ... DO NOT EDIT! */`).
- Defines per-entrypoint parameter structs used to marshal WGL/OpenGL calls across module/ABI boundaries (likely PE-side thunk -> Unix-side implementation via `wine/unixlib`).

### Important Symbols / Configuration
- Include guard: `__WINE_OPENGL32_UNIXLIB_H`.
- Core bootstrap struct:
  - `process_attach_params { UINT64 call_gl_debug_message_callback; }` suggests callback trampoline/plumbing setup at attach time.
- WGL bridge structs early in file:
  - `wglCopyContext_params`, `wglDeleteContext_params`, `wglSetPixelFormat_params`, `wglSwapBuffers_params`, etc.
- Massive pattern of OpenGL structs:
  - `gl<Function>_params` with fields matching GL function signatures.
  - Most include leading `TEB *teb` for thread/context association.
  - Return values are carried explicitly in `ret` fields for non-void APIs (`GLboolean`, `GLenum`, `GLuint`, pointers, etc.).
- Extension coverage is broad (`ARB`, `EXT`, `NV`, `AMD`, `ATI`, `OES`, `SGIX`, etc.), indicating generated support for legacy + modern APIs.

### Dependencies
- Win32/Wine internals: `ntstatus.h`, `windef.h`, `winbase.h`, `winternl.h`, `wingdi.h`, `ntuser.h`.
- GL/WGL type systems: `wine/wgl.h`.
- Cross-boundary dispatch infrastructure: `wine/unixlib.h`.

### Integration Role
- Acts as the shared contract for call marshalling between caller stubs and Unix-side GL dispatch handlers.
- Ensures binary-stable argument packing for thousands of GL entrypoints without hand-written wrappers.
- Central to correctness of `opengl32` thunking and context-thread behavior in Wine.

### Risks
- ABI fragility: field order/type changes break caller/callee compatibility.
- Pointer-heavy params (`const void*`, output buffers) require strict validation/copy rules in implementation; bad handling can cause memory safety issues.
- Generator drift risk: registry updates or generator bugs can silently desync signatures.
- Very large surface area makes manual auditing difficult; extension aliases increase chance of inconsistent handling.

### Study Notes
- Treat as generated artifact; investigate generator + downstream dispatch table for real behavior changes.
- For debugging a specific API failure, trace:
  1. `glXxx_params` struct here,
  2. matching Unixlib dispatch opcode/table entry,
  3. Unix-side handler implementation.
- Chunk ends mid-definition (`glReferencePlaneSGIX_params`), so remaining declarations/opcodes are expected in chunk 2.
