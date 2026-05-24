## CHUNK: `sources/gaming/wine/dlls/opengl32/thunks.c` (`chunk-e4e57072a1f5-00006-of-00007`)

**Purpose**
- This chunk is a thunk/dispatch layer: many `static WINAPI` OpenGL/WGL entrypoints package arguments into `*_params` structs and forward to `UNIX_CALL(...)`.
- It also starts/continues the extension lookup data: `extension_procs[]` (function pointer list) and `extension_registry[]` (name → function → version/extension gating metadata).

**Important symbols / configuration**
- Call wrapper pattern: `struct <func>_params args = { .teb = NtCurrentTeb(), ... }`, then `UNIX_CALL(<func>, &args)`, with `TRACE`/`WARN`.
- Return-value wrappers set/read `args.ret` for non-`void` APIs (`glVideoCaptureNV`, `wglAllocateMemoryNV`, etc.).
- Handle translation guardrails appear in selected APIs:
  - `glWaitSync`: `get_sync_from_handle(...)` + `set_gl_error(GL_INVALID_VALUE)` on failure.
  - WGL pbuffer APIs: `get_pbuffer_from_handle(...)` before forwarding.
- Registry shape (from visible entries):  
  `{ "name", function_ptr, core_major, core_minor, { required_exts..., GL_EXTENSION_COUNT } }`.
- `extension_procs[]` includes both GL and WGL functions and many vendor suffix variants (`ARB/EXT/NV/ATI/MESA/...`).

**Dependencies**
- Internal bridge/runtime: `UNIX_CALL`, `NtCurrentTeb`, `NTSTATUS`, `TRACE`, `WARN`, `wine_dbgstr_longlong`.
- OpenGL/WGL typedefs/enums and many extension constants (`GL_ARB_*`, `GL_EXT_*`, etc.).
- Local helper APIs and types (seen by use): `get_sync_from_handle`, `get_pbuffer_from_handle`, `set_gl_error`, `registry_entry`.

**Integration role**
- This chunk is central to extension exposure and dynamic proc resolution: wrappers provide the callable entrypoints, and registry/proc arrays provide discoverability and capability gating.
- It likely feeds `wglGetProcAddress`-style dispatch and extension filtering based on runtime-supported core version/extensions.

**Risks**
- High maintenance risk: duplicated boilerplate across thousands of wrappers; mismatch in signature/params struct/log format is easy to introduce.
- Data consistency risk: `extension_procs[]` and `extension_registry[]` must stay synchronized with actual implementations and gating metadata.
- Validation is mostly pass-through; aside from specific handle conversions, bad pointers/invalid values are not deeply checked here (delegated downstream).
- Performance/log noise risk if `TRACE` is enabled in hot paths.

**Study notes**
- Treat this as generated-style infrastructure, not hand-crafted business logic.
- For onboarding/debugging: follow one function end-to-end (wrapper → `UNIX_CALL` target → registry entry gating).
- When adding/changing an extension function, expect three coordinated updates: wrapper function, `extension_procs[]`, and `extension_registry[]` entry with correct core/ext requirements.
- This is a partial chunk; full registration/lookup behavior requires adjacent chunks for complete tables and resolver logic.
