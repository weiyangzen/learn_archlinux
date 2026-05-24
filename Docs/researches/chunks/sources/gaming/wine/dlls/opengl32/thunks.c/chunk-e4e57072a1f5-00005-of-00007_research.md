## CHUNK: `sources/gaming/wine/dlls/opengl32/thunks.c` (`chunk-e4e57072a1f5-00005-of-00007`)

### Purpose
This chunk is a dense wrapper/thunk block for many OpenGL entry points. Each function marshals Win32-side arguments into a `*_params` struct, attaches thread context (`NtCurrentTeb()`), forwards via `UNIX_CALL(...)`, logs via `TRACE`, and logs failures via `WARN`.  
It is the Windows-to-Unix call bridge layer for Wine’s `opengl32` API surface.

### Important symbols and configuration patterns
- `struct <glFunction>_params args = { ... }`: per-API ABI contract for marshaling.
- `NtCurrentTeb()`: injected into every call, indicating per-thread state is part of the bridge contract.
- `UNIX_CALL(<glFunction>, &args)`: central dispatch into Unix-side implementation.
- `NTSTATUS status`: standardized call status/error path.
- `TRACE(...)` / `WARN(...)`: debug instrumentation around every thunk.
- Return-value pattern for non-void calls: `return args.ret;` after `UNIX_CALL` (seen in `glUnmap*`, `glVDPAU*` returning boolean/handles).

### Dependency footprint (visible in chunk)
- Wine runtime primitives/macros: `NtCurrentTeb`, `NTSTATUS`, `TRACE`, `WARN`, `wine_dbgstr_longlong`.
- OpenGL type system and extension namespaces: core + `ARB/EXT/NV/OES/ATI/AMD/APPLE/IBM/INTEL/SGIS/NVX`.
- A matching Unix-side dispatcher and identical `*_params` struct definitions are required; this file is tightly coupled to those definitions.

### Integration role
- Exposes a very broad GL API surface (texture ops, DSA texture ops, uniform uploads, transform feedback, VDPAU interop, vertex attrib/VAO setup, legacy/vendor calls).
- Normalizes all calls through one transport path (`UNIX_CALL`) so higher layers can treat these as regular `opengl32` exports while backend execution happens in Unix-side code.
- Helps preserve extension compatibility by forwarding many vendor-specific variants, not only modern core functions.

### Risks / review hotspots
- High copy-paste/codegen sensitivity: one wrong field order/type in any `*_params` struct or initializer can silently corrupt calls.
- ABI drift risk: thunk signature, params struct, and Unix handler must stay perfectly synchronized.
- Pointer lifetime/safety: many forwarded raw pointers (`const void *`, `const GLuint *`, etc.) depend on backend consuming data correctly and synchronously.
- Logging format/type mismatch risk (`%d`, `%Id`, long-long debug helpers) can hide diagnostics or misreport values.
- Variant explosion risk: same logical API appears in many extension forms; behavior skew between variants is easy to introduce.
- Worth verifying in full source/generation pipeline: some OES fixed-point vertex wrappers in this chunk appear to have fewer scalar params than their naming suggests (`glVertex2xOES`, `glVertex3xOES`, `glVertex4xOES`), which may be intentional in this partial view or a signature-generation issue.

### Study notes
- Treat this file as generated thunk inventory, not algorithmic logic.
- Best way to audit is by family:
1. `glTex*` / `glTexture*` (texture state/storage/subimage/page commitment/memory-backed storage).
2. `glUniform*` / `glUniformMatrix*` / `glUniformHandle*`.
3. `glVertexArray*`, `glVertexAttrib*`, `glVertex*Pointer*`.
4. Interop/special blocks (`glVDPAU*`, `glTransformFeedback*`).
- For correctness checks, diff function signatures against:
1. corresponding `*_params` struct fields,
2. Unix-side handlers,
3. official GL prototypes (especially extension variants).
