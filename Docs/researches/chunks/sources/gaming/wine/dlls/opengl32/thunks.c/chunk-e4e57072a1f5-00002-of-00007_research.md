## `sources/gaming/wine/dlls/opengl32/thunks.c` (CHUNK `00002/00007`)

**Purpose**
- This chunk is an auto-generated/templated thunk layer for `opengl32`: each exported GL entrypoint marshals arguments into a `struct <func>_params` and forwards to the Unix-side implementation via `UNIX_CALL(...)`.
- It covers a wide span of APIs: texture copy/upload variants, object create/delete/gen families, draw/dispatch commands, framebuffer ops, debug/perf APIs, and many extension/vendor entrypoints (`ARB/EXT/NV/AMD/ATI/APPLE/SGIX/OES/...`).

**Important symbols and conventions**
- `NtCurrentTeb()` is stored in every arg struct (`.teb = NtCurrentTeb()`), indicating thread-context handoff is mandatory for cross-boundary calls.
- `UNIX_CALL(function, &args)` is the core bridge; non-zero `NTSTATUS` triggers `WARN(...)`.
- `TRACE(...)` logs all incoming parameters; pointer-heavy APIs are logged as `%p`, integer-like handles as `%d`, 64-bit handles sometimes via `wine_dbgstr_longlong(...)`.
- Return-value functions read `args.ret` after `UNIX_CALL` (e.g., `glCreateProgram`, `glGetAttribLocation`, `glGetGraphicsResetStatus`).
- Notable special case: `glGetInteger64v` first tries `get_integer(pname, &integer)` and only falls back to `UNIX_CALL` if that fast path fails.

**Dependencies**
- Wine internal plumbing/macros: `UNIX_CALL`, `TRACE`, `WARN`, `NTSTATUS`, `NtCurrentTeb`, and helper formatting like `wine_dbgstr_longlong`.
- Matching Unix-side handlers and shared param-struct definitions must exist for every thunk (`struct glX_params` ABI coupling).

**Integration role**
- Acts as the Windows-facing dispatch surface in Wine’s OpenGL stack, translating Win32-side GL calls into Unix backend calls while preserving function signatures and extension coverage.
- This layer is mechanically consistent, making it a key compatibility surface for apps relying on legacy + vendor-specific GL entrypoints.

**Risks / maintenance concerns**
- ABI drift risk: if a param struct or Unix handler signature changes without synchronized thunk regeneration, calls can silently corrupt arguments.
- Logging overhead/noise: unconditional `TRACE` formatting on very hot paths (draw/get loops) can be expensive in debug builds.
- Pointer/size correctness is critical for `*SubData`, `*Get*`, indirect draw, and buffer-offset APIs (`GLintptr/GLsizeiptr`).
- High extension density increases chance of subtle per-extension mismatch (especially similarly named core vs EXT/ARB/NV variants).

**Study notes**
- Treat this file as generated glue, not business logic; behavior differences usually live in Unix handlers or dispatch tables.
- When debugging a specific API, verify three points: thunk struct field mapping, Unix handler implementation, and return propagation via `args.ret`.
- The `glGetInteger64v` local fast path is an outlier worth checking first for state-query discrepancies.
