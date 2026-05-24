# Research: sources/gaming/wine/dlls/opengl32/thunks.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/opengl32/thunks.c`
Chunk count: 7

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/opengl32/thunks.c/chunk-e4e57072a1f5-00001-of-00007_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/wine/dlls/opengl32/thunks.c/chunk-e4e57072a1f5-00002-of-00007_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/gaming/wine/dlls/opengl32/thunks.c/chunk-e4e57072a1f5-00003-of-00007_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/gaming/wine/dlls/opengl32/thunks.c/chunk-e4e57072a1f5-00004-of-00007_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/gaming/wine/dlls/opengl32/thunks.c/chunk-e4e57072a1f5-00005-of-00007_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/gaming/wine/dlls/opengl32/thunks.c/chunk-e4e57072a1f5-00006-of-00007_research.md` |
| 7 | 1572864-1731223 | `Docs/researches/chunks/sources/gaming/wine/dlls/opengl32/thunks.c/chunk-e4e57072a1f5-00007-of-00007_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-e4e57072a1f5-00001-of-00007`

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

### Chunk 2: `chunk-e4e57072a1f5-00002-of-00007`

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

### Chunk 3: `chunk-e4e57072a1f5-00003-of-00007`

## CHUNK Notes — `sources/gaming/wine/dlls/opengl32/thunks.c` (bytes 524288–786432)

### Purpose
This chunk is a large, repetitive dispatch layer of `opengl32` thunk wrappers: each `gl*` Win32 entrypoint packs arguments into a `struct <func>_params`, sets `.teb = NtCurrentTeb()`, then forwards via `UNIX_CALL(<func>, &args)`. It logs via `TRACE(...)` and warns on nonzero `NTSTATUS`.

### Important Symbols / Patterns
- Core call pattern:
  - `struct <name>_params args = { ... }`
  - `NTSTATUS status;`
  - `if ((status = UNIX_CALL(<name>, &args))) WARN(...)`
- Return-value thunks use `return args.ret;` (e.g., `glIs*`, `glGet*Index`, `glMap*`).
- Frequent alias coverage for extension variants: `ARB`, `EXT`, `NV`, `SGIS`, `OES`, `APPLE`, etc., mapping many API names to the same bridging mechanism.
- Notable special-case validation:
  - `glGetSynciv` / `glIsSync` call `get_sync_from_handle(...)`; on invalid sync, set GL error or return false early.
- Debug formatting helpers appear for 64-bit values:
  - `wine_dbgstr_longlong(...)` in traces for handles/offsets/sizes.

### Dependencies
- Wine/Nt runtime: `NtCurrentTeb()`, `NTSTATUS`.
- Wine logging macros: `TRACE`, `WARN`.
- Thunk transport macro/mechanism: `UNIX_CALL`.
- Per-function generated param structs (defined elsewhere in file/build output).
- GL helper hooks used in a few wrappers: `get_sync_from_handle`, `set_gl_error`.

### Integration Role
- Sits between Windows OpenGL API consumers and Wine’s Unix-side GL implementation.
- Normalizes ABI crossing and marshaling for a very broad API surface (core + many legacy/vendor extensions).
- Ensures each exported entrypoint has a stable wrapper with uniform error/log behavior.

### Risks / Maintenance Concerns
- High-volume generated code: easy to miss subtle per-function mismatches (type/signature/format-string drift).
- Error handling is mostly “warn-only”; failures depend on downstream semantics and may be silent to apps unless GL state is explicitly set (as done for sync special cases).
- Pointer-heavy calls (`void*`, `const void**`, mapped buffer returns) make ABI correctness critical across the thunk boundary.
- Extension duplication increases regression surface when updating generator logic.

### Study Notes
- Treat this as generator output rather than hand-maintained logic; review upstream generation scripts/macros for real behavior changes.
- For bug triage, compare:
  1. wrapper signature,
  2. `*_params` struct layout,
  3. unix-side handler signature,
  4. special-case prechecks (sync/object handle translation).
- This chunk spans mostly `glGet*`, `glIs*`, `glMap*`, `glMulti*`, `glNamed*`, and `glMultiTex*` families, illustrating the uniform thunk template.

### Chunk 4: `chunk-e4e57072a1f5-00004-of-00007`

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

### Chunk 5: `chunk-e4e57072a1f5-00005-of-00007`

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

### Chunk 6: `chunk-e4e57072a1f5-00006-of-00007`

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

### Chunk 7: `chunk-e4e57072a1f5-00007-of-00007`

## `sources/gaming/wine/dlls/opengl32/thunks.c` (chunk `e4e57072a1f5-00007-of-00007`)

- **Purpose**
  - This chunk is the tail of a very large `extension_registry` table plus the name-lookup helpers.
  - The table maps OpenGL/WGL symbol names (strings) to function pointers and metadata used for resolving callable entry points.

- **Important symbols / configuration**
  - `extension_registry[]` entries follow a uniform struct literal pattern:
    - `"functionName"`
    - function pointer symbol (e.g., `glProgramUniform*`, `glVertexAttrib*`, `wgl*`)
    - two integer fields (commonly `0,0`, `1,3`, `4,5`, etc.; likely version/profile gating metadata)
    - extension requirement list terminated by `GL_EXTENSION_COUNT`
  - This chunk includes many families:
    - Core/ARB/EXT/NV/AMD variants for uniforms, vertex attribs, DSA texture/buffer/framebuffer calls
    - Legacy/fixed-point/OES compatibility calls
    - WGL extension functions at the end
  - `registry_entry_cmp(const void *a, const void *b)` compares a lookup name to `entry->name` via `strcmp`.
  - `get_function_entry(const char *name)` performs `bsearch()` on `extension_registry` using `ARRAYSIZE`.

- **Dependencies**
  - C library: `strcmp`, `bsearch`.
  - Project macros/types defined elsewhere: `ARRAYSIZE`, `struct registry_entry`, `extension_registry`.
  - Large enum namespace of `GL_*`/`WGL_*` extension identifiers and sentinel `GL_EXTENSION_COUNT`.

- **Integration role**
  - Provides fast symbol-to-registry resolution for OpenGL thunk/proc-address paths.
  - Centralizes feature gating metadata so higher-level dispatch logic can decide whether an entry is exposed/usable in the current context.

- **Risks**
  - `bsearch` requires strict lexical sort by `name`; any out-of-order insertion can silently break lookups.
  - Duplicate or near-duplicate aliases (`ARB`/`EXT`/vendor variants) increase maintenance error risk.
  - Incorrect extension/version metadata in an entry can expose unsupported functions or hide valid ones.
  - Very large manual table is brittle for edits and review.

- **Study notes**
  - This chunk starts mid-table and ends with lookup helpers; struct definition and gating semantics are outside this chunk.
  - Field semantics for the two integer columns are inferred from patterns, not directly proven here.
  - Practical validation targets: sort-order checks, duplicate-name detection, and extension-list consistency tests.
