## `sources/gaming/wine/dlls/opengl32/thunks.c` (chunk `e4e57072a1f5-00001-of-00007`)

### Purpose
This chunk is the generated Win32-to-Unix thunk layer for Wine’s `opengl32` DLL.  
Each OpenGL/WGL entrypoint marshals arguments into a per-function `*_params` struct, tags with thread context (`NtCurrentTeb()`), and dispatches via `UNIX_CALL(...)` to the Unix-side implementation.

### Important symbols and patterns
- `WINE_DEFAULT_DEBUG_CHANNEL(opengl)`: routes `TRACE`/`WARN` diagnostics to Wine’s `opengl` debug channel.
- `UNIX_CALL(name, &args)`: core cross-boundary dispatch mechanism.
- `struct <func>_params`: generated marshaling ABI for each GL/WGL call.
- Handle conversion helpers used before dispatch:
  - `get_context_from_handle(...)` for `HGLRC`.
  - `get_sync_from_handle(...)` for `GLsync`.
- Local state/error helpers used in selected paths:
  - `get_integer(...)` fast path for some `glGet*`.
  - `set_gl_error(GL_INVALID_VALUE)` in invalid sync-handle case.
- Export shape in this chunk:
  - Public `WINAPI` functions for core GL/WGL APIs.
  - Many `static WINAPI` extension thunks (likely later referenced by proc-address tables).

### Dependencies
- Windows/Wine headers: `ntstatus.h`, `windef.h`, `winbase.h`, `wingdi.h`.
- Internal bridge headers: `unixlib.h`, `private.h`.
- Debug infra: `wine/debug.h`.
- Requires matching Unix-side handlers and matching `*_params` struct layouts.

### Integration role
This file is a central ABI adapter between Windows app calls (`opengl32.dll`) and Wine’s Unix GL backend.  
It preserves Windows calling conventions and handle semantics while delegating real rendering/driver work to Unix-side code.

### Risks and caveats
- Generated code: manual edits are fragile and likely overwritten.
- ABI drift risk: any mismatch between generated thunks, `*_params` definitions, and Unix handlers can corrupt calls.
- Pointer-heavy APIs pass raw pointers across the bridge; correctness depends on strict lifetime/thread assumptions.
- Error handling is mostly “warn and continue”; some failures may only be visible in logs.
- Logging uses `%d` for many GL enums/bitfields and `%Id` for pointer-sized ints; format mistakes would be hard to audit in such large generated output.
- Chunk ends mid-function (`glCopyPathNV`), so registration/dispatch tables are not visible here.

### Study notes
- Treat this as mechanically generated transport code, not business logic.
- For behavior bugs, inspect Unix-side implementations and handle-mapping code first.
- For extension availability issues, follow where these `static` thunk symbols are bound into `wglGetProcAddress`/dispatch tables in later chunks/files.
- Use `WINEDEBUG=+opengl` traces to correlate app calls with thunk dispatch and NTSTATUS failures.
