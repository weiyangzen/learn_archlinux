### `sources/gaming/wine/dlls/opengl32/unix_thunks.c` (chunk `782eb5de1ee2-00006-of-00013`)

**Purpose in this chunk**
- Defines Unix-side thunk handlers for WGL extension calls (pbuffer, swap interval, renderer query, pixel format attrs).
- Declares the large `__wine_unix_call_funcs[]` dispatch table that maps Unix call indices to thunk functions (`wgl_*`, core `gl_*`, and many `ext_gl*`/`ext_wgl*` entries).
- Starts the `_WIN64` WOW64 bridge section: 32-bit caller argument structs (`PTR32`) are converted and forwarded to 64-bit OpenGL/WGL implementations.

**Important symbols and patterns**
- `ext_wgl*` handlers:
  - Resolve backend via `get_dc_funcs()`, `get_pbuffer_funcs()`, or `teb->glTable`.
  - Return `STATUS_NOT_IMPLEMENTED` when function pointer is absent.
- `__wine_unix_call_funcs[]`:
  - Massive ordered function table; includes classic GL entry points plus extension-heavy coverage.
  - Ends with WGL extension thunks.
- `C_ASSERT(ARRAYSIZE(__wine_unix_call_funcs) == funcs_count)`:
  - Enforces table length consistency with expected function count.
- WOW64 thunks (`wow64_gl_*`, `wow64_wgl_*`):
  - Marshal `PTR32` fields using `ULongToPtr`.
  - Resolve 64-bit `TEB` via `get_teb64(params->teb)`.
  - Call through `teb->glTable` / helper wrappers (`wrap_gl*`, `wrap_wgl*`).
  - Track selected GL state via `set_context_attribute(...)`.
  - Some queries use special paths (`wrap_glGet*`, `return_wow64_string`, explicit pointer writeback in `wow64_gl_glGetPointerv`).

**Dependencies and integration role**
- Depends on:
  - `struct opengl_funcs` function-pointer vtable.
  - TEB/context helpers (`get_teb64`, `get_context_funcs`, `get_dc_funcs`, `get_pbuffer_funcs`).
  - Wrapper helpers (`wrap_glClear`, `wrap_glDrawPixels`, `wrap_glGetError`, etc.) and state-cache helpers (`set_context_attribute`, `resolve_default_fbo`).
  - NT status contract (`STATUS_SUCCESS`, `STATUS_NOT_IMPLEMENTED`).
- Integration role:
  - Core ABI boundary between Wine PE-side opengl32 calls and Unix OpenGL driver calls.
  - WOW64 section is critical for 32-bit apps on 64-bit Wine processes.

**Risks / maintenance concerns**
- Dispatch-table ordering is fragile: even with count assertion, wrong ordering can break call-ID to function mapping.
- High copy-paste density in WOW64 wrappers increases risk of subtle marshal bugs (wrong field type, wrong pointer arg, missed wrapper).
- State tracking is selective; many calls mark `-1 /* unsupported */`, so cache completeness depends on wrapper/query logic elsewhere.
- Pointer-width transitions (`PTR32` ⇄ native pointer) are correctness-critical for out params and client memory pointers.

**Study notes**
- Verify where `funcs_count` and call IDs are generated/defined to understand ABI stability guarantees.
- Audit helper wrappers (`wrap_gl*`) to see where behavior is virtualized (default FBO handling, string lifetime, error/state interception).
- For debugging misbehavior, prioritize:
  - dispatch index alignment,
  - WOW64 pointer marshaling paths,
  - and calls using custom wrappers vs direct `funcs->p_*` forwarding.
