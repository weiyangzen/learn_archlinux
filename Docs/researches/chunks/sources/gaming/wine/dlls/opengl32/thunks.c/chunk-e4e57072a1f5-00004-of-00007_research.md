## `sources/gaming/wine/dlls/opengl32/thunks.c` (chunk `e4e57072a1f5` 00004/00007)

- **Purpose**
  - This chunk is a large, repetitive thunk layer: each exported GL entrypoint wraps arguments into a `struct <func>_params`, sets `.teb = NtCurrentTeb()`, calls `UNIX_CALL(<func>, &args)`, logs via `TRACE`, and logs failures via `WARN`.
  - It bridges Win32-side `opengl32` calls to Wine’s Unix-side OpenGL implementation.

- **Important symbols / patterns**
  - `static <ret> WINAPI gl...(...)` wrappers for many APIs (core + extension variants: `ARB`, `EXT`, `NV`, `AMD`, `ATI`, `OES`, `SGIX`, `SUN`, etc.).
  - `NTSTATUS status` checked after `UNIX_CALL(...)`.
  - Return-value wrappers (`GLuint`, `GLenum`, `GLboolean`, `GLint`, etc.) read back from `args.ret`.
  - Debug formatting helpers for 64-bit values: `wine_dbgstr_longlong(...)`.
  - Format strings use `%d`, `%f`, `%p`, `%Id` depending on type.

- **Dependencies visible in chunk**
  - Wine runtime/threading: `NtCurrentTeb()`.
  - Wine logging infra: `TRACE`, `WARN`.
  - Cross-boundary call mechanism: `UNIX_CALL`.
  - Per-function marshaling structs: `struct gl..._params` (defined elsewhere, likely generated/shared with Unix side).
  - GL typedefs/enums from OpenGL headers.

- **Integration role**
  - Acts as ABI-preserving glue between Windows GL API surface and backend Unix driver calls.
  - Provides broad extension coverage without implementing GL logic locally; logic is delegated to Unix-call targets with the same function names.

- **Risks / maintenance concerns**
  - Pointer-heavy APIs (`const void *`, arrays, strings) depend on correct marshaling/lifetime across the boundary.
  - Signature drift risk: if wrapper prototype, params struct, and Unix handler diverge, failures may be silent except `WARN`.
  - Logging type mismatches are easy in this style (`%d` vs unsigned/enum widths), which can obscure debugging.
  - High-volume generated boilerplate increases chance of copy-generation inconsistencies across extension aliases.

- **Study notes**
  - For behavior/bugs of a specific GL call, this file is usually not the semantic source; inspect the Unix-side handler invoked by `UNIX_CALL`.
  - Use this layer to verify: argument forwarding, return-path handling (`args.ret`), and whether a symbol is exposed at all.
  - Good candidates for targeted audits: functions with string/blob inputs (`glShaderSource*`, `glProgramBinary`, path/font APIs) and 64-bit sync/memory APIs.
