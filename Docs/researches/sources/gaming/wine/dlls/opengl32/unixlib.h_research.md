# Research: sources/gaming/wine/dlls/opengl32/unixlib.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/opengl32/unixlib.h`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/opengl32/unixlib.h/chunk-fcf971a6e8eb-00001-of-00002_research.md` |
| 2 | 262144-470251 | `Docs/researches/chunks/sources/gaming/wine/dlls/opengl32/unixlib.h/chunk-fcf971a6e8eb-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-fcf971a6e8eb-00001-of-00002`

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

### Chunk 2: `chunk-fcf971a6e8eb-00002-of-00002`

## Chunk Notes: `sources/gaming/wine/dlls/opengl32/unixlib.h` (chunk `...00002-of-00002`)

### Purpose
This chunk is the back half of a large ABI header defining Wine’s Unix-call bridge for `opengl32`. It contains:
- Per-API parameter structs for a very large set of GL/WGL entry points.
- The tail of `enum unix_funcs`, which assigns stable dispatch IDs (`unix_gl*`, `unix_wgl*`) plus `funcs_count`.
- Final bridge helpers: `UNIX_CALL(...)` macro and debug-callback payload struct.

### Important Symbols / Configuration
- `struct <glFunc>_params` pattern:
  - First field is almost always `TEB *teb` (thread context passed through the bridge).
  - Remaining fields mirror the GL/WGL function signature.
  - Functions with return values include `ret` field in the struct (e.g., `GLboolean ret`, `BOOL ret`, handles/pointers).
- `enum unix_funcs`:
  - Central opcode list for Unix dispatch.
  - Order is critical because callers/callees must agree on numeric IDs.
  - Includes both legacy fixed-function GL and many vendor/extension paths (`ARB`, `EXT`, `NV`, `ATI`, `OES`, etc.).
- `UNIX_CALL(func, params)`:
  - Convenience macro mapping to `WINE_UNIX_CALL(unix_##func, params)`.
- `struct gl_debug_message_callback_params`:
  - Includes `dispatch_callback_params dispatch`.
  - Uses `UINT64` for client callback/user pointers (`debug_callback`, `debug_user`) to carry pointer values across ABI boundaries.
  - Flexible trailing message buffer via `char message[1]`.

### Dependencies
- OpenGL typedefs (`GL*` scalar/object/pointer types, `GLsync`, etc.).
- Wine/Windows types (`TEB`, `HDC`, `HGLRC`, `BOOL`, `UINT*`, etc.).
- Bridge/runtime types/macros: `dispatch_callback_params`, `WINE_UNIX_CALL`.
- Internal pixel format type: `struct wgl_pixel_format` (used by `get_pixel_formats_params`).

### Integration Role
This header is effectively the contract between:
- Windows-facing `opengl32` entry stubs, and
- Unix-side Wine GL implementation/dispatcher.

The structs define wire-format payloads for calls; `unix_funcs` defines the dispatch index space; macro/params structs provide invocation and callback plumbing.

### Risks
- ABI fragility: any field/order/type change can break call marshalling.
- Enum drift: `unix_funcs` ordering must stay synchronized with dispatcher tables and wrappers.
- Cross-arch pointer safety: pointer-like values must remain width-safe (`UINT64` handling is deliberate).
- Return-field type mismatches (`BOOL` vs `GLboolean`, handle types) can cause subtle bugs.
- Flexible message payload (`message[1]`) requires strict length validation at runtime.

### Study Notes
- Treat this file as generated/authoritative ABI data, not hand-edited logic.
- When debugging wrong-function dispatch, verify `unix_funcs` index alignment first.
- For callback issues, inspect packing/serialization of `gl_debug_message_callback_params`.
- For WGL failures, inspect `get_pixel_formats_params` and related `wgl*` struct marshalling paths together with the Unix dispatcher implementation.
