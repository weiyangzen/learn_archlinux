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
